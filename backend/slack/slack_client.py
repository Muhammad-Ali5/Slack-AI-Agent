"""
slack_client.py

Slack Client Manager
Responsible for communicating with the Slack Web API.
"""

from typing import Optional

from slack_sdk import WebClient
from slack_sdk.errors import SlackApiError

from config import SLACK_BOT_TOKEN
from utils.logger import logger


class SlackClient:

    def __init__(self):

        self.client = WebClient(token=SLACK_BOT_TOKEN)

        logger.info("Slack Client Initialized")

    # ==========================================================
    # Send Message
    # ==========================================================

    def send_message(
        self,
        channel: str,
        text: str,
    ) -> dict:

        try:

            response = self.client.chat_postMessage(

                channel=channel,

                text=text,

            )

            return {

                "success": True,

                "message_ts": response["ts"],

                "channel": response["channel"],

            }

        except SlackApiError as e:

            logger.exception("Slack Send Message Failed")

            return {

                "success": False,

                "error": str(e),

            }

    # ==========================================================
    # Send Thread Reply
    # ==========================================================

    def send_thread_reply(

        self,

        channel: str,

        thread_ts: str,

        text: str,

    ) -> dict:

        try:

            response = self.client.chat_postMessage(

                channel=channel,

                thread_ts=thread_ts,

                text=text,

            )

            return {

                "success": True,

                "thread_ts": response["ts"]

            }

        except SlackApiError as e:

            logger.exception("Thread Reply Failed")

            return {

                "success": False,

                "error": str(e),

            }

    # ==========================================================
    # Channel Information
    # ==========================================================

    def get_channel_info(self, channel: str):

        try:

            response = self.client.conversations_info(

                channel=channel

            )

            return {

                "success": True,

                "channel": response["channel"]

            }

        except SlackApiError as e:

            logger.exception("Get Channel Info Failed")

            return {

                "success": False,

                "error": str(e),

            }

    # ==========================================================
    # User Information
    # ==========================================================

    def get_user_info(self, user_id: str):

        try:

            response = self.client.users_info(

                user=user_id

            )

            return {

                "success": True,

                "user": response["user"]

            }

        except SlackApiError as e:

            logger.exception("Get User Info Failed")

            return {

                "success": False,

                "error": str(e),

            }

    # ==========================================================
    # List Channels
    # ==========================================================

    def list_channels(self):

        try:

            response = self.client.conversations_list()

            return {

                "success": True,

                "channels": response["channels"]

            }

        except SlackApiError as e:

            logger.exception("List Channels Failed")

            return {

                "success": False,

                "error": str(e),

            }

    # ==========================================================
    # Test Connection
    # ==========================================================

    def test_connection(self):

        try:

            response = self.client.auth_test()

            return {

                "success": True,

                "workspace": response["team"],

                "bot": response["user"],

            }

        except SlackApiError as e:

            logger.exception("Slack Connection Failed")

            return {

                "success": False,

                "error": str(e),

            }