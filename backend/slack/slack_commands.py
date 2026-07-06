"""
slack_commands.py

Slack Slash Commands

Supported Commands:

/impactai
/education
/career
/health
/environment
/accessibility
"""

from slack_bolt import App

from config import (
    SLACK_BOT_TOKEN,
    SLACK_SIGNING_SECRET,
)

from agents.impact_agent import ImpactAgent
from utils.logger import logger


# ==========================================================
# Slack App
# ==========================================================

slack_app = App(
    token=SLACK_BOT_TOKEN,
    signing_secret=SLACK_SIGNING_SECRET,
)

impact_agent = ImpactAgent()


# ==========================================================
# Generic Command Handler
# ==========================================================

def process_command(
    ack,
    respond,
    command,
    prefix=""
):

    ack()

    try:

        user_id = command["user_id"]

        query = command["text"]

        if prefix:
            query = f"{prefix} {query}"

        logger.info(
            f"Slash Command | {prefix or 'impactai'} | User={user_id}"
        )

        result = impact_agent.run(
            message=query,
            user_id=user_id,
        )

        respond(result["response"])

    except Exception:

        logger.exception("Slash Command Failed")

        respond("❌ Unable to process your request.")


# ==========================================================
# /impactai
# ==========================================================

@slack_app.command("/impactai")
def impactai_command(ack, respond, command):

    process_command(
        ack,
        respond,
        command
    )


# ==========================================================
# /education
# ==========================================================

@slack_app.command("/education")
def education_command(ack, respond, command):

    process_command(
        ack,
        respond,
        command,
        prefix="education"
    )


# ==========================================================
# /career
# ==========================================================

@slack_app.command("/career")
def career_command(ack, respond, command):

    process_command(
        ack,
        respond,
        command,
        prefix="career"
    )


# ==========================================================
# /health
# ==========================================================

@slack_app.command("/health")
def health_command(ack, respond, command):

    process_command(
        ack,
        respond,
        command,
        prefix="health"
    )


# ==========================================================
# /environment
# ==========================================================

@slack_app.command("/environment")
def environment_command(ack, respond, command):

    process_command(
        ack,
        respond,
        command,
        prefix="environment"
    )


# ==========================================================
# /accessibility
# ==========================================================

@slack_app.command("/accessibility")
def accessibility_command(ack, respond, command):

    process_command(
        ack,
        respond,
        command,
        prefix="accessibility"
    )