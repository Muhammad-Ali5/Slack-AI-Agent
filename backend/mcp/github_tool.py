"""
github_tool.py

GitHub MCP Tool
"""

import requests


class GitHubTool:
    """
    GitHub MCP Tool

    Responsible for interacting with GitHub.
    """

    BASE_URL = "https://api.github.com"

    def __init__(self):

        pass

    # ==========================================================
    # Main Entry
    # ==========================================================

    def run(self, query: str):

        query = query.lower()

        # Future Intent Detection

        if "repository" in query or "repo" in query:

            return self.search_repositories(query)

        elif "user" in query:

            return self.search_user(query)

        return {

            "success": False,

            "tool": "GitHub",

            "message": "GitHub command not recognized."

        }

    # ==========================================================
    # Search Repository
    # ==========================================================

    def search_repositories(self, query: str):

        try:

            response = requests.get(

                f"{self.BASE_URL}/search/repositories",

                params={

                    "q": query

                }

            )

            response.raise_for_status()

            data = response.json()

            return {

                "success": True,

                "tool": "GitHub",

                "total_count": data.get("total_count", 0),

                "items": data.get("items", [])[:5]

            }

        except Exception as e:

            return {

                "success": False,

                "tool": "GitHub",

                "message": str(e)

            }

    # ==========================================================
    # Search User
    # ==========================================================

    def search_user(self, username: str):

        try:

            username = username.replace("user", "").strip()

            response = requests.get(

                f"{self.BASE_URL}/users/{username}"

            )

            response.raise_for_status()

            return {

                "success": True,

                "tool": "GitHub",

                "user": response.json()

            }

        except Exception as e:

            return {

                "success": False,

                "tool": "GitHub",

                "message": str(e)

            }