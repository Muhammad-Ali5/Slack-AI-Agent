"""
conversation_store.py

Temporary in-memory conversation storage.

Later this can be replaced with:
- Redis
- PostgreSQL
- MongoDB
- Vector Database
"""


class ConversationStore:
    """
    Stores conversation history for each user.
    """

    def __init__(self):
        self._store = {}

    # ==========================================================
    # Get Entire Conversation
    # ==========================================================

    def get_conversation(self, user_id: str) -> list:
        """
        Return the complete conversation history.
        """

        return self._store.get(user_id, [])

    # ==========================================================
    # Save Message
    # ==========================================================

    def save_message(
        self,
        user_id: str,
        role: str,
        message: str
    ) -> None:
        """
        Save one message into the conversation history.
        """

        if user_id not in self._store:
            self._store[user_id] = []

        self._store[user_id].append(
            {
                "role": role,
                "message": message
            }
        )

    # ==========================================================
    # Get Last N Messages
    # ==========================================================

    def get_recent_messages(
        self,
        user_id: str,
        limit: int = 10
    ) -> list:
        """
        Return the most recent conversation messages.
        """

        conversation = self.get_conversation(user_id)

        return conversation[-limit:]

    # ==========================================================
    # Clear Conversation
    # ==========================================================

    def clear_conversation(self, user_id: str) -> None:
        """
        Remove all conversation history for a user.
        """

        self._store[user_id] = []

    # ==========================================================
    # Delete User
    # ==========================================================

    def delete_conversation(self, user_id: str) -> None:
        """
        Completely remove a user's conversation.
        """

        self._store.pop(user_id, None)

    # ==========================================================
    # Check User Exists
    # ==========================================================

    def user_exists(self, user_id: str) -> bool:
        """
        Check whether a user has stored conversation history.
        """

        return user_id in self._store

    # ==========================================================
    # Count Messages
    # ==========================================================

    def conversation_length(self, user_id: str) -> int:
        """
        Return total number of stored messages.
        """

        return len(self.get_conversation(user_id))