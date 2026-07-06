"""
models.py

Data models used by the Memory System.
"""

from dataclasses import dataclass, field
from typing import List


# ==========================================================
# Single Message
# ==========================================================

@dataclass
class Message:
    """
    Represents one message in a conversation.
    """

    role: str
    content: str


# ==========================================================
# Conversation
# ==========================================================

@dataclass
class Conversation:
    """
    Represents a complete conversation.
    """

    user_id: str
    messages: List[Message] = field(default_factory=list)

    # ------------------------------------------------------

    def add_user_message(self, message: str):

        self.messages.append(
            Message(
                role="user",
                content=message
            )
        )

    # ------------------------------------------------------

    def add_assistant_message(self, message: str):

        self.messages.append(
            Message(
                role="assistant",
                content=message
            )
        )

    # ------------------------------------------------------

    def get_messages(self):

        return self.messages

    # ------------------------------------------------------

    def total_messages(self):

        return len(self.messages)

    # ------------------------------------------------------

    def clear(self):

        self.messages.clear()