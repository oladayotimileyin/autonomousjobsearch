"""Email validation utilities."""

import re
from typing import Dict


def validate_email(email: str) -> Dict[str, bool]:
    """Validate an email address format.

    Args:
        email: Email address to validate.

    Returns:
        Dict with 'is_valid' and 'reason' if invalid.
    """
    if not email:
        return {"is_valid": False, "reason": "Email is empty"}

    # Basic format validation
    pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    if not re.match(pattern, email):
        return {"is_valid": False, "reason": "Invalid email format"}

    # Check for common invalid patterns
    if email.count("@") != 1:
        return {"is_valid": False, "reason": "Multiple @ symbols"}

    local_part, domain = email.split("@")

    if len(local_part) > 64:
        return {"is_valid": False, "reason": "Local part too long"}

    if len(domain) > 255:
        return {"is_valid": False, "reason": "Domain too long"}

    # Check for disposable email domains
    disposable_domains = {
        "mailinator.com", "tempmail.com", "throwaway.email",
        "guerrillamail.com", "trashmail.com",
    }
    if domain.lower() in disposable_domains:
        return {"is_valid": False, "reason": "Disposable email domain"}

    return {"is_valid": True, "reason": ""}


async def check_deliverability(email: str) -> Dict[str, bool]:
    """Check if an email address is likely deliverable.

    Args:
        email: Email address to check.

    Returns:
        Dict with deliverability assessment.
    """
    # Basic validation first
    validation = validate_email(email)
    if not validation["is_valid"]:
        return {"is_deliverable": False, "reason": validation["reason"]}

    # In production, perform DNS MX record lookup and SMTP check
    # For now, return a basic assessment based on domain reputation
    _, domain = email.split("@")

    # Well-known domains are likely deliverable
    known_domains = {
        "gmail.com", "yahoo.com", "outlook.com", "hotmail.com",
        "icloud.com", "protonmail.com",
    }

    if domain.lower() in known_domains:
        return {"is_deliverable": True, "confidence": "high"}

    return {"is_deliverable": True, "confidence": "unknown"}
