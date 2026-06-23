# ─────────────────────────────────────────────────────────────────────────────
# groq_service.py
#
# Responsibilities:
#   • Connect to Groq API
#   • Send chat completion requests
#   • Format messages for LLM
#   • Return raw model response
# ─────────────────────────────────────────────────────────────────────────────

# ── 1. Imports ───────────────────────────────────────────────────────────────

from groq import Groq

from config.settings import settings
from utils.logger import app_logger


# ── 2. Groq Client Initialization ────────────────────────────────────────────

client = Groq(
    api_key=settings.GROQ_API_KEY
)


# ── 3. Groq Service Class ────────────────────────────────────────────────────

class GroqService:
    """
    Handles communication with Groq LLM API.
    """

    def generate_response(
        self,
        messages: list,
        temperature: float = None,
        max_tokens: int = None,
    ) -> str:
        """
        Send messages to Groq LLM and return response text.

        Args:
            messages: Chat history in OpenAI format
            temperature: randomness control
            max_tokens: response length limit

        Returns:
            str: LLM response
        """

        try:
            app_logger.info("Sending request to Groq API")

            response = client.chat.completions.create(
                model=settings.GROQ_MODEL,
                messages=messages,
                temperature=temperature or settings.TEMPERATURE,
                max_tokens=max_tokens or settings.MAX_TOKENS,
            )

            content = response.choices[0].message.content

            app_logger.info("Groq response received successfully")

            return content

        except Exception as e:
            app_logger.error(f"Groq API error: {str(e)}")

            return (
                "Sorry, I encountered an error while processing your request."
            )


# ── 4. Singleton instance ────────────────────────────────────────────────────

groq_service = GroqService()