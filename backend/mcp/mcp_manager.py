"""
mcp_manager.py

Main MCP Manager for ImpactAI.

Responsible for routing requests to external tools.
"""

from mcp.github_tool import GitHubTool
from mcp.google_drive_tool import GoogleDriveTool
from mcp.notion_tool import NotionTool
from mcp.calendar_tool import CalendarTool


class MCPManager:
    """
    Central MCP Tool Manager.
    """

    def __init__(self):

        self.github = GitHubTool()

        self.drive = GoogleDriveTool()

        self.notion = NotionTool()

        self.calendar = CalendarTool()

    # ==========================================================
    # Execute Tool
    # ==========================================================

    def execute(
        self,
        tool_name: str,
        query: str
    ):

        if tool_name == "github":

            return self.github.run(query)

        elif tool_name == "google_drive":

            return self.drive.run(query)

        elif tool_name == "notion":

            return self.notion.run(query)

        elif tool_name == "calendar":

            return self.calendar.run(query)

        return {
            "success": False,
            "message": f"Unknown MCP Tool: {tool_name}"
        }