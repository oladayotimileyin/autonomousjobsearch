"""Webhook endpoints for external service callbacks."""

from fastapi import APIRouter, Request

router = APIRouter()


@router.post("/clerk")
async def clerk_webhook(request: Request) -> dict:
    """Handle Clerk authentication webhooks.

    Args:
        request: Incoming webhook request.

    Returns:
        Acknowledgment.
    """
    # In production, verify webhook signature and process user events
    body = await request.json()
    event_type = body.get("type", "unknown")
    return {"status": "received", "event_type": event_type}


@router.post("/email-events")
async def email_events_webhook(request: Request) -> dict:
    """Handle email service event webhooks (opens, clicks, bounces).

    Args:
        request: Incoming webhook request.

    Returns:
        Acknowledgment.
    """
    # In production, process email tracking events
    body = await request.json()
    return {"status": "received", "events_count": len(body) if isinstance(body, list) else 1}
