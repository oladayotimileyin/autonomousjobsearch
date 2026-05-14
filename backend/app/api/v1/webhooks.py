"""Webhook endpoints for external service callbacks."""

import hashlib
import hmac
import logging
from typing import Optional

from fastapi import APIRouter, HTTPException, Request, status

from app.core.config import settings

router = APIRouter()
logger = logging.getLogger(__name__)


def _verify_svix_signature(
    payload: bytes,
    headers: dict,
    secret: str,
) -> bool:
    """Verify Clerk webhook signature using Svix signing scheme.

    Svix uses HMAC-SHA256 with a base64-decoded secret and a message
    composed of msg_id.timestamp.body.

    Args:
        payload: Raw request body bytes.
        headers: Request headers dict.
        secret: Webhook signing secret (with or without whsec_ prefix).

    Returns:
        True if signature is valid.
    """
    import base64

    msg_id = headers.get("svix-id")
    timestamp = headers.get("svix-timestamp")
    signature_header = headers.get("svix-signature")

    if not msg_id or not timestamp or not signature_header:
        return False

    # Remove whsec_ prefix if present and base64 decode the secret
    if secret.startswith("whsec_"):
        secret = secret[6:]

    try:
        secret_bytes = base64.b64decode(secret)
    except Exception:
        # If secret is not base64 encoded, use it as-is encoded to bytes
        secret_bytes = secret.encode("utf-8")

    # Construct the signed content: msg_id.timestamp.body
    signed_content = f"{msg_id}.{timestamp}.{payload.decode('utf-8')}"
    expected_signature = hmac.new(
        secret_bytes,
        signed_content.encode("utf-8"),
        hashlib.sha256,
    )

    # Svix signature header may contain multiple signatures separated by spaces
    # Each signature is prefixed with version, e.g. "v1,<base64_signature>"
    expected_b64 = base64.b64encode(expected_signature.digest()).decode("utf-8")

    for sig in signature_header.split(" "):
        parts = sig.split(",", 1)
        if len(parts) == 2 and parts[0] == "v1":
            if hmac.compare_digest(parts[1], expected_b64):
                return True

    return False


def _verify_hmac_signature(
    payload: bytes,
    signature: Optional[str],
    secret: str,
) -> bool:
    """Verify a generic HMAC-SHA256 signature.

    Args:
        payload: Raw request body bytes.
        signature: The signature from the request header.
        secret: Shared secret for HMAC computation.

    Returns:
        True if signature is valid.
    """
    if not signature or not secret:
        return False

    expected = hmac.new(
        secret.encode("utf-8"),
        payload,
        hashlib.sha256,
    ).hexdigest()

    return hmac.compare_digest(signature, expected)


@router.post("/clerk")
async def clerk_webhook(request: Request) -> dict:
    """Handle Clerk authentication webhooks.

    Verifies the Svix webhook signature before processing the event.
    Fails closed: rejects all requests if the webhook secret is not configured.

    Args:
        request: Incoming webhook request.

    Returns:
        Acknowledgment.

    Raises:
        HTTPException: If signature verification fails or secret is not configured.
    """
    body = await request.body()

    # Fail closed: reject webhooks when signing secret is not configured
    if not settings.CLERK_WEBHOOK_SECRET:
        logger.error("Clerk webhook secret not configured")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Webhook secret not configured",
        )

    headers = {
        "svix-id": request.headers.get("svix-id"),
        "svix-timestamp": request.headers.get("svix-timestamp"),
        "svix-signature": request.headers.get("svix-signature"),
    }

    if not _verify_svix_signature(body, headers, settings.CLERK_WEBHOOK_SECRET):
        logger.warning("Clerk webhook signature verification failed")
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid webhook signature",
        )

    try:
        import json

        payload = json.loads(body)
    except (json.JSONDecodeError, ValueError):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid JSON payload",
        )

    event_type = payload.get("type", "unknown")
    logger.info(f"Received Clerk webhook event: {event_type}")

    return {"status": "received", "event_type": event_type}


@router.post("/email-events")
async def email_events_webhook(request: Request) -> dict:
    """Handle email service event webhooks (opens, clicks, bounces).

    Verifies the HMAC signature from the email provider before processing.
    Fails closed: rejects all requests if the email webhook secret is not configured.

    Args:
        request: Incoming webhook request.

    Returns:
        Acknowledgment.

    Raises:
        HTTPException: If signature verification fails or secret is not configured.
    """
    body = await request.body()

    # Fail closed: reject webhooks when signing secret is not configured
    if not settings.EMAIL_WEBHOOK_SECRET:
        logger.error("Email webhook secret not configured")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Webhook secret not configured",
        )

    # Verify signature using the email provider's signing mechanism
    # Resend and SendGrid both support HMAC-based webhook verification
    signature = request.headers.get("x-webhook-signature") or request.headers.get(
        "x-sendgrid-signature"
    )

    if not signature:
        # Secret is configured but no signature provided - reject
        logger.warning("Email webhook received without signature header")
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Missing webhook signature",
        )

    if not _verify_hmac_signature(body, signature, settings.EMAIL_WEBHOOK_SECRET):
        logger.warning("Email webhook signature verification failed")
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid webhook signature",
        )

    try:
        import json

        payload = json.loads(body)
    except (json.JSONDecodeError, ValueError):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid JSON payload",
        )

    events_count = len(payload) if isinstance(payload, list) else 1
    logger.info(f"Received {events_count} email event(s)")

    return {"status": "received", "events_count": events_count}
