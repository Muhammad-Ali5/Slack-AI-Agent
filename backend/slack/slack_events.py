"""
slack_events.py

Slack Events Handler

Receives Slack Events API requests
and forwards user messages to ImpactAI.
"""

from slack_bolt import App
from slack_bolt.adapter.fastapi import SlackRequestHandler

from config import (
    SLACK_BOT_TOKEN,
    SLACK_SIGNING_SECRET,
)

from agents.impact_agent import ImpactAgent
from utils.logger import logger

# ==========================================================
# Initialize Slack App
# ==========================================================

slack_app = App(

    token=SLACK_BOT_TOKEN,

    signing_secret=SLACK_SIGNING_SECRET

)

handler = SlackRequestHandler(slack_app)

impact_agent = ImpactAgent()


# ==========================================================
# App Mention
# ==========================================================

@slack_app.event("app_mention")
def handle_app_mention(event, say):

    try:

        user_id = event["user"]

        text = event["text"]

        logger.info(f"Slack Mention : {user_id}")

        result = impact_agent.run(

            message=text,

            user_id=user_id,

        )

        say(result["response"])

    except Exception as e:

        logger.exception("Slack Mention Failed")

        say("Sorry, something went wrong.")


# ==========================================================
# Direct Messages
# ==========================================================

@slack_app.event("message")
def handle_message(event, say):

    try:

        # Ignore bot messages
        if event.get("bot_id"):

            return

        # Ignore channel messages
        if event.get("channel_type") != "im":

            return

        user_id = event["user"]

        text = event["text"]

        logger.info(f"Direct Message : {user_id}")

        result = impact_agent.run(

            message=text,

            user_id=user_id,

        )

        say(result["response"])

    except Exception as e:

        logger.exception("Slack Message Failed")

        say("Sorry, something went wrong.")


# ==========================================================
# Member Joined
# ==========================================================

@slack_app.event("member_joined_channel")
def member_joined(event, say):

    logger.info("New Member Joined Channel")

    say(
        "👋 Welcome! I'm ImpactAI.\n"
        "Ask me anything about Education, Career, Health, Environment or Accessibility."
    )


# ==========================================================
# URL Verification
# ==========================================================

def get_handler():

    return handler