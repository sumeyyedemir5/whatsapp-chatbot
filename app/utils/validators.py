"""
Validation utilities for chat inputs.

This module ensures all user inputs are safe, clean, and structured
before being processed by business logic or stored in the database.
"""

import re


# ----------------------------
# PHONE VALIDATION
# ----------------------------

PHONE_REGEX = re.compile(r"^(\\+90|0)?5\\d{9}$")


def validate_phone(phone: str) -> bool:
    """
    Validates Turkish phone numbers.

    Accepted formats:
    - 05XXXXXXXXX
    - +905XXXXXXXXX
    - 5XXXXXXXXX
    """

    if not phone:
        return False

    phone = phone.replace(" ", "")

    return bool(PHONE_REGEX.match(phone))


# ----------------------------
# NAME VALIDATION
# ----------------------------

def validate_name(name: str) -> bool:
    """
    Validates customer name.

    Rules:
    - Must not be empty
    - Must contain only letters and spaces
    - Minimum length 2
    """

    if not name:
        return False

    name = name.strip()

    if len(name) < 2:
        return False

    return bool(re.match(r"^[a-zA-ZçÇğĞıİöÖşŞüÜ ]+$", name))


# ----------------------------
# GENERIC TEXT VALIDATION
# ----------------------------

def validate_text(text: str) -> bool:
    """
    Basic validation for general text fields.
    """

    if not text:
        return False

    return len(text.strip()) > 0
