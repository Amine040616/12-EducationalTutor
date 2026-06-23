# ─────────────────────────────────────────────────────────────────────────────
# safety_service.py
#
# Responsibilities:
#   • Coordinate all safety checks
#   • Audit blocked prompts
#   • Return refusal responses
# ─────────────────────────────────────────────────────────────────────────────

from utils.logger import app_logger

from safety.input_filter import check_prompt_safety
from safety.output_filter import check_output_safety
from safety.refusal_policy import get_refusal_response


class SafetyService:
    """
    Main safety orchestration service.
    """

    def validate_prompt(
        self,
        session_id: str,
        prompt: str,
    ):
        """
        Validate incoming user prompt.
        """

        is_safe, reason = check_prompt_safety(prompt)

        if not is_safe:

            app_logger.warning(
                f"[BLOCKED INPUT] "
                f"session={session_id} "
                f"reason={reason} "
                f"prompt={prompt}"
            )

            return {
                "safe": False,
                "reason": reason,
                "response": get_refusal_response(reason),
            }

        return {
            "safe": True,
            "reason": "",
        }

    def validate_response(
        self,
        session_id: str,
        response: str,
    ):
        """
        Validate generated output.
        """

        is_safe, reason = check_output_safety(response)

        if not is_safe:

            app_logger.warning(
                f"[BLOCKED OUTPUT] "
                f"session={session_id} "
                f"reason={reason}"
            )

            return {
                "safe": False,
                "reason": reason,
                "response": get_refusal_response(reason),
            }

        return {
            "safe": True,
            "reason": "",
        }


safety_service = SafetyService()