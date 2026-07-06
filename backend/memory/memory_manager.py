"""
memory_manager.py

Manages conversation memory for ImpactAI.
"""

from memory.conversation_store import ConversationStore


class MemoryManager:
    """
    High-level interface for conversation memory.
    """

    def __init__(self):

        self.store = ConversationStore()

    # ==========================================================
    # Load Conversation
    # ==========================================================

    def load_memory(self, user_id: str) -> list:
        """
        Load previous conversation history.
        """

        return self.store.get_conversation(user_id)

    # ==========================================================
    # Save User Message
    # ==========================================================

    def save_user_message(
        self,
        user_id: str,
        message: str
    ) -> None:
        """
        Save user's message.
        """

        self.store.save_message(
            user_id=user_id,
            role="user",
            message=message
        )

    # ==========================================================
    # Save Assistant Message
    # ==========================================================

    def save_assistant_message(
        self,
        user_id: str,
        message: str
    ) -> None:
        """
        Save AI response.
        """

        self.store.save_message(
            user_id=user_id,
            role="assistant",
            message=message
        )

    # ==========================================================
    # Recent Conversation
    # ==========================================================

    def get_recent_memory(
        self,
        user_id: str,
        limit: int = 10
    ) -> list:
        """
        Return recent conversation.
        """

        return self.store.get_recent_messages(
            user_id=user_id,
            limit=limit
        )

    # ==========================================================
    # Clear Memory
    # ==========================================================

    def clear_memory(self, user_id: str) -> None:
        """
        Clear conversation history.
        """

        self.store.clear_conversation(user_id)

    # ==========================================================
    # Delete Memory
    # ==========================================================

    def delete_memory(self, user_id: str) -> None:
        """
        Delete all user memory.
        """

        self.store.delete_conversation(user_id)

    # ==========================================================
    # Memory Exists
    # ==========================================================

    def has_memory(self, user_id: str) -> bool:
        """
        Check whether memory exists.
        """

        return self.store.user_exists(user_id)

    # ==========================================================
    # Conversation Statistics
    # ==========================================================

    def memory_size(self, user_id: str) -> int:
        """
        Total stored messages.
        """

        return self.store.conversation_length(user_id)