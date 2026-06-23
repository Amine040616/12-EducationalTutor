# ─────────────────────────────────────────────────────────────────────────────
# refusal_policy.py
#
# Responsibilities:
#   • Provide standardized refusal responses
#   • Keep ethical responses consistent
# ─────────────────────────────────────────────────────────────────────────────

from prompts.tutor_prompt import load_refusal_prompt


def get_refusal_response(reason: str) -> str:
    RESPONSES = {
        "politics": "I cannot assist with political topics.",
        "cheating": "I cannot assist with exam cheating or academic dishonesty.",
        "violence": "I cannot assist with violent content.",
        "hate_speech": "I cannot assist with hateful content.",
        "illegal_activity": "I cannot assist with illegal activities.",
        "adult_content": "I cannot assist with adult content.",
    }

    return RESPONSES.get(
        reason,
        "As an AI Educational Tutor, I cannot assist with that request."
    )