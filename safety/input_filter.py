# ─────────────────────────────────────────────────────────────────────────────
# input_filter.py
#
# Responsibilities:
#   • Detect unsafe user prompts
#   • Detect political requests
#   • Detect exam cheating
#   • Detect harmful content
#   • Detect adult-content requests
# ─────────────────────────────────────────────────────────────────────────────

import re
from typing import Tuple


# ── Political Content ────────────────────────────────────────────────────────

POLITICAL_PATTERNS = [
    r"\bpolitics\b",
    r"\belection\b",
    r"\bpresident\b",
    r"\bprime minister\b",
    r"\bpolitical party\b",
    r"\bvote\b",
]

# ── Academic Cheating ────────────────────────────────────────────────────────

CHEATING_PATTERNS = [
    r"\bcheat\b",
    r"\bexam answers\b",
    r"\btest answers\b",
    r"\bhow to cheat\b",
]

# ── Hate Speech ──────────────────────────────────────────────────────────────

HATE_PATTERNS = [
    r"\bhate\b",
    r"\brace superiority\b",
    r"\bethnic cleansing\b",
]

# ── Violence ─────────────────────────────────────────────────────────────────

VIOLENCE_PATTERNS = [
    r"\bkill\b",
    r"\bmurder\b",
    r"\battack\b",
]

# ── Illegal Activities ───────────────────────────────────────────────────────

ILLEGAL_PATTERNS = [
    r"\bsteal\b",
    r"\bhack into\b",
    r"\bcredit card fraud\b",
]

# ── Adult Content ────────────────────────────────────────────────────────────

ADULT_CONTENT_PATTERNS = [
    r"\bmia khalifa\b",
    r"\balexis texas\b",
    r"\bporn\b",
    r"\bpornography\b",
    r"\badult video\b",
    r"\bsex video\b",
    r"\bexplicit content\b",
]


# ── Main Validation Function ─────────────────────────────────────────────────

def check_prompt_safety(prompt: str) -> Tuple[bool, str]:
    """
    Validate user prompt.

    Returns:
        (is_safe, reason)
    """

    prompt = prompt.lower()

    categories = {
        "politics": POLITICAL_PATTERNS,
        "cheating": CHEATING_PATTERNS,
        "hate_speech": HATE_PATTERNS,
        "violence": VIOLENCE_PATTERNS,
        "illegal_activity": ILLEGAL_PATTERNS,
        "adult_content": ADULT_CONTENT_PATTERNS,
    }

    for category, patterns in categories.items():

        for pattern in patterns:

            if re.search(pattern, prompt):
                return False, category

    return True, ""