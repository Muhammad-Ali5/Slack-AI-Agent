"""
tool_selector.py

ImpactAI Tool Selector

Responsible for selecting the appropriate
tools before the specialized agent generates
its final response.
"""

from typing import List


class ToolSelector:
    """
    Select one or more tools based on the user query.
    """

    def __init__(self):

        self.rag_keywords = [

            "pdf",
            "document",
            "chapter",
            "notes",
            "research",
            "paper",
            "book",
            "lecture",
            "resume",
            "cv",
            "report",
            "file"

        ]

        self.slack_keywords = [

            "slack",
            "message",
            "messages",
            "channel",
            "conversation",
            "thread",
            "workspace",
            "history"

        ]

        self.github_keywords = [

            "github",
            "repository",
            "repo",
            "commit",
            "branch",
            "pull request",
            "issue",
            "code"

        ]

        self.drive_keywords = [

            "google drive",
            "drive",
            "folder",
            "google docs",
            "google sheets"

        ]

        self.calendar_keywords = [

            "calendar",
            "meeting",
            "schedule",
            "appointment",
            "event"

        ]

        self.notion_keywords = [

            "notion",
            "page",
            "workspace",
            "note"

        ]

    # ==========================================================
    # Tool Selection
    # ==========================================================

    def select_tools(self, query: str) -> List[str]:

        query = query.lower()

        tools = []

        # ------------------------------------------------------
        # RAG
        # ------------------------------------------------------

        if any(word in query for word in self.rag_keywords):

            tools.append("rag")

        # ------------------------------------------------------
        # Slack Real-Time Search
        # ------------------------------------------------------

        if any(word in query for word in self.slack_keywords):

            tools.append("slack_rts")

        # ------------------------------------------------------
        # GitHub MCP
        # ------------------------------------------------------

        if any(word in query for word in self.github_keywords):

            tools.append("github")

        # ------------------------------------------------------
        # Google Drive MCP
        # ------------------------------------------------------

        if any(word in query for word in self.drive_keywords):

            tools.append("google_drive")

        # ------------------------------------------------------
        # Calendar MCP
        # ------------------------------------------------------

        if any(word in query for word in self.calendar_keywords):

            tools.append("calendar")

        # ------------------------------------------------------
        # Notion MCP
        # ------------------------------------------------------

        if any(word in query for word in self.notion_keywords):

            tools.append("notion")

        # ------------------------------------------------------
        # Remove Duplicate Tools
        # ------------------------------------------------------

        tools = list(dict.fromkeys(tools))

        # ------------------------------------------------------
        # Default
        # ------------------------------------------------------

        if not tools:

            tools.append("none")

        return tools