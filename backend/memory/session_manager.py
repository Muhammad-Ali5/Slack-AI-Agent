"""
session_manager.py

Manages user sessions for ImpactAI.

Later this can be connected with:
- Slack User IDs
- Database Sessions
- Authentication
"""


class SessionManager:
    """
    Manages active user sessions.
    """

    def __init__(self):

        self.active_sessions = {}

    # ==========================================================
    # Create Session
    # ==========================================================

    def create_session(self, user_id: str) -> None:
        """
        Create a new user session.
        """

        if user_id not in self.active_sessions:

            self.active_sessions[user_id] = {
                "status": "active"
            }

    # ==========================================================
    # Check Session
    # ==========================================================

    def has_session(self, user_id: str) -> bool:
        """
        Check whether a session exists.
        """

        return user_id in self.active_sessions

    # ==========================================================
    # Get Session
    # ==========================================================

    def get_session(self, user_id: str):
        """
        Return session information.
        """

        return self.active_sessions.get(user_id)

    # ==========================================================
    # End Session
    # ==========================================================

    def end_session(self, user_id: str) -> None:
        """
        End a user's session.
        """

        self.active_sessions.pop(user_id, None)

    # ==========================================================
    # Get All Active Sessions
    # ==========================================================

    def get_all_sessions(self) -> dict:
        """
        Return all active sessions.
        """

        return self.active_sessions

    # ==========================================================
    # Total Active Users
    # ==========================================================

    def total_sessions(self) -> int:
        """
        Return total active sessions.
        """

        return len(self.active_sessions)

    # ==========================================================
    # Clear All Sessions
    # ==========================================================

    def clear_sessions(self) -> None:
        """
        Remove all active sessions.
        """

        self.active_sessions.clear()