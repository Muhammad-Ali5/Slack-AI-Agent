"""
slack_search.py

Slack Real-Time Search (RTS)

Provides searching capabilities across:
- Messages
- Channels
- Users
- Files

Used by ToolNode through the ToolSelector.
"""

from slack_sdk import WebClient
from slack_sdk.errors import SlackApiError

from config import SLACK_BOT_TOKEN
from utils.logger import logger


class SlackSearch:

    def __init__(self):

        self.client = WebClient(token=SLACK_BOT_TOKEN)

        logger.info("Slack Real-Time Search Initialized")

    # ==========================================================
    # Search Messages
    # ==========================================================

    def search_messages(self, query: str):

        try:

            response = self.client.search_messages(
                query=query
            )

            return {

                "success": True,

                "tool": "Slack RTS",

                "type": "messages",

                "total": response["messages"]["total"],

                "matches": response["messages"]["matches"]

            }

        except SlackApiError as e:

            logger.exception("Slack Message Search Failed")

            return {

                "success": False,

                "error": str(e)

            }

    # ==========================================================
    # Search Files
    # ==========================================================

    def search_files(self, query: str):

        try:

            response = self.client.search_files(
                query=query
            )

            return {

                "success": True,

                "tool": "Slack RTS",

                "type": "files",

                "total": response["files"]["total"],

                "matches": response["files"]["matches"]

            }

        except SlackApiError as e:

            logger.exception("Slack File Search Failed")

            return {

                "success": False,

                "error": str(e)

            }

    # ==========================================================
    # Search Channels
    # ==========================================================

    def search_channels(self, keyword: str):

        try:

            response = self.client.conversations_list()

            channels = []

            for channel in response["channels"]:

                if keyword.lower() in channel["name"].lower():

                    channels.append({

                        "id": channel["id"],

                        "name": channel["name"]

                    })

            return {

                "success": True,

                "tool": "Slack RTS",

                "channels": channels

            }

        except SlackApiError as e:

            logger.exception("Slack Channel Search Failed")

            return {

                "success": False,

                "error": str(e)

            }

    # ==========================================================
    # Search Users
    # ==========================================================

    def search_users(self, keyword: str):

        try:

            response = self.client.users_list()

            users = []

            for user in response["members"]:

                name = user.get("real_name", "")

                if keyword.lower() in name.lower():

                    users.append({

                        "id": user["id"],

                        "name": name

                    })

            return {

                "success": True,

                "tool": "Slack RTS",

                "users": users

            }

        except SlackApiError as e:

            logger.exception("Slack User Search Failed")

            return {

                "success": False,

                "error": str(e)

            }

    # ==========================================================
    # Main Router
    # ==========================================================

    def run(self, query: str):

        query_lower = query.lower()

        if "message" in query_lower:

            return self.search_messages(query)

        elif "file" in query_lower:

            return self.search_files(query)

        elif "channel" in query_lower:

            keyword = query.replace("channel", "").strip()

            return self.search_channels(keyword)

        elif "user" in query_lower:

            keyword = query.replace("user", "").strip()

            return self.search_users(keyword)

        return {

            "success": False,

            "message": "No Slack search action detected."

        }