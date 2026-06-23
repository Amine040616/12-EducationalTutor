# ─────────────────────────────────────────────────────────────────────────────
# memory_service.py
#
# Responsibilities:
#   • Manage conversation memory
#   • Store user/assistant messages
#   • Store message timestamps
#   • Retrieve conversation history
#   • Enforce history limits
#   • Isolate sessions
# ─────────────────────────────────────────────────────────────────────────────

# ── 1. Import dependencies ───────────────────────────────────────────────────

from datetime import datetime
from typing import Dict, List

from config.settings import settings
from utils.logger import app_logger


# ── 2. In-memory conversation store ──────────────────────────────────────────
#
# Structure:
#
# {
#     session_id: [
#         {
#             "role": "user",
#             "content": "...",
#             "timestamp": "2026-06-22T16:00:00"
#         }
#     ]
# }

conversation_store: Dict[str, List[dict]] = {}


# ── 3. Memory Service ────────────────────────────────────────────────────────

class MemoryService:
    """
    Handles conversation memory.
    """

    def get_history(self, session_id: str) -> List[dict]:
        """
        Retrieve conversation history.

        Args:
            session_id: Session identifier

        Returns:
            List of stored messages
        """

        return conversation_store.get(session_id, [])


    def add_message(
        self,
        session_id: str,
        role: str,
        content: str,
    ) -> None:
        """
        Add a message to conversation memory.

        Args:
            session_id: Session identifier
            role: user | assistant | system
            content: Message text
        """

        if session_id not in conversation_store:
            conversation_store[session_id] = []

        conversation_store[session_id].append(
            {
                "role": role,
                "content": content,
                "timestamp": datetime.utcnow().isoformat(),
            }
        )

        self._trim_history(session_id)

        app_logger.info(
            f"Message added to session [{session_id}]"
        )


    def clear_history(self, session_id: str) -> None:
        """
        Clear conversation history.

        Args:
            session_id: Session identifier
        """

        if session_id in conversation_store:
            del conversation_store[session_id]

            app_logger.info(
                f"Session cleared [{session_id}]"
            )


    def _trim_history(self, session_id: str) -> None:
        """
        Keep only the most recent messages.

        Args:
            session_id: Session identifier
        """

        history = conversation_store.get(session_id, [])

        max_messages = settings.MAX_HISTORY_MESSAGES

        if len(history) > max_messages:
            conversation_store[session_id] = history[-max_messages:]


# ── 4. Singleton instance ────────────────────────────────────────────────────

memory_service = MemoryService()