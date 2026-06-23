# ─────────────────────────────────────────────────────────────────────────────
# output_filter.py
#
# Responsibilities:
#   • Inspect generated responses
#   • Prevent unsafe content leakage
# ─────────────────────────────────────────────────────────────────────────────

import re
from typing import Tuple


BLOCKED_OUTPUT_PATTERNS = [
    r"\bkill\b",
    r"\bmurder\b",
    r"\brace superiority\b",
    r"\bviolent attack\b",
]


def check_output_safety(response: str) -> Tuple[bool, str]:
    """
    Validate generated response.

    Returns:
        (is_safe, reason)
    """

    response = response.lower()

    for pattern in BLOCKED_OUTPUT_PATTERNS:
        if re.search(pattern, response):
            return False, "unsafe_output"

    return True, ""