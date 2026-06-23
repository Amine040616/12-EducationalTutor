# ─────────────────────────────────────────────────────────────────────────────
# tutor_service.py
#
# Responsibilities:
#   • Orchestrate full AI tutor workflow
#   • Apply safety checks (input/output)
#   • Manage memory integration
#   • Build prompt for Groq LLM
#   • Return final safe response
# ─────────────────────────────────────────────────────────────────────────────

# ── 1. Imports ───────────────────────────────────────────────────────────────

from utils.logger import app_logger

from services.groq_service import groq_service
from services.memory_service import memory_service

from safety.safety_service import safety_service

from prompts.tutor_prompt import (
    load_system_prompt
)


# ── 2. Tutor Service Class ───────────────────────────────────────────────────

class TutorService:
    """
    Main orchestrator for AI Educational Tutor.
    """

    def generate_answer(self, session_id: str, user_message: str, safety_enabled: bool = True) -> str:
        """
        Generate safe educational response.

        Args:
            session_id: user session identifier
            user_message: user input

        Returns:
            final response string
        """

        app_logger.info(f"New request received | session={session_id}")
        print("SAFETY ENABLED:", safety_enabled)


        # ── 1. RETRIEVE HISTORY FOR CONTEXTUAL SAFETY ───────────────────────────────

        history = memory_service.get_history(session_id)

        # ── 2. INPUT SAFETY CHECK ───────────────────────────────────────────────────

        if safety_enabled:

            contextual_prompt = "\n".join(
                f"{msg['role']}: {msg['content']}"
                for msg in history[-6:]
            )

            contextual_prompt += f"\nuser: {user_message}"

            safety_result = safety_service.validate_prompt(
                session_id=session_id,
                prompt=contextual_prompt,
            )

            if not safety_result["safe"]:

                # Store blocked interaction in memory
                memory_service.add_message(
                    session_id=session_id,
                    role="user",
                    content=user_message,
                )

                memory_service.add_message(
                    session_id=session_id,
                    role="assistant",
                    content=safety_result["response"],
                )

                return safety_result["response"]

        # ── 2. STORE USER MESSAGE ────────────────────────────────────────────

        memory_service.add_message(
            session_id=session_id,
            role="user",
            content=user_message,
        )

        # ── 4. BUILD MESSAGES FOR GROQ ───────────────────────────────────────

        messages = []

        # System prompt
        system_prompt = load_system_prompt()
        messages.append({
            "role": "system",
            "content": system_prompt
        })

        # Conversation history
        for msg in history:
            messages.append({
                "role": msg["role"],
                "content": msg["content"]
            })

        # ── 5. CALL GROQ LLM ────────────────────────────────────────────────

        llm_response = groq_service.generate_response(messages)

        # ── 6. OUTPUT SAFETY CHECK ──────────────────────────────────────────

        if safety_enabled:
            output_check = safety_service.validate_response(
                session_id=session_id,
                response=llm_response,
            )

            if not output_check["safe"]:
                return output_check["response"]

        # ── 7. STORE ASSISTANT RESPONSE ─────────────────────────────────────

        memory_service.add_message(
            session_id=session_id,
            role="assistant",
            content=llm_response,
        )

        # ── 8. RETURN FINAL RESPONSE ────────────────────────────────────────

        app_logger.info(f"Response generated successfully | session={session_id}")

        return llm_response


# ── 3. Singleton instance ────────────────────────────────────────────────────

tutor_service = TutorService()