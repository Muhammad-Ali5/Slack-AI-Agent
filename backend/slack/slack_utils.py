"""
slack_utils.py

Utility functions for formatting Slack responses.
"""

from datetime import datetime


# ==========================================================
# Plain Text
# ==========================================================

def plain_text(message: str):

    return {

        "response_type": "in_channel",

        "text": message

    }


# ==========================================================
# Success Message
# ==========================================================

def success_message(message: str):

    return {

        "response_type": "in_channel",

        "blocks": [

            {

                "type": "section",

                "text": {

                    "type": "mrkdwn",

                    "text": f"✅ *Success*\n\n{message}"

                }

            }

        ]

    }


# ==========================================================
# Error Message
# ==========================================================

def error_message(message: str):

    return {

        "response_type": "ephemeral",

        "blocks": [

            {

                "type": "section",

                "text": {

                    "type": "mrkdwn",

                    "text": f"❌ *Error*\n\n{message}"

                }

            }

        ]

    }


# ==========================================================
# AI Response Card
# ==========================================================

def ai_response(

    title: str,

    response: str,

    agent: str = "ImpactAI"

):

    return {

        "response_type": "in_channel",

        "blocks": [

            {

                "type": "header",

                "text": {

                    "type": "plain_text",

                    "text": title

                }

            },

            {

                "type": "divider"

            },

            {

                "type": "section",

                "text": {

                    "type": "mrkdwn",

                    "text": response

                }

            },

            {

                "type": "context",

                "elements": [

                    {

                        "type": "mrkdwn",

                        "text": f"🤖 {agent}"

                    },

                    {

                        "type": "mrkdwn",

                        "text": datetime.now().strftime("%d-%m-%Y %H:%M")

                    }

                ]

            }

        ]

    }


# ==========================================================
# Loading Message
# ==========================================================

def loading_message():

    return {

        "response_type": "ephemeral",

        "text": "⏳ Processing your request..."

    }


# ==========================================================
# Divider
# ==========================================================

def divider():

    return {

        "type": "divider"

    }


# ==========================================================
# Markdown Section
# ==========================================================

def markdown(text: str):

    return {

        "type": "section",

        "text": {

            "type": "mrkdwn",

            "text": text

        }

    }


# ==========================================================
# Button
# ==========================================================

def button(

    text: str,

    action_id: str,

    value: str

):

    return {

        "type": "button",

        "text": {

            "type": "plain_text",

            "text": text

        },

        "action_id": action_id,

        "value": value

    }


# ==========================================================
# Action Row
# ==========================================================

def actions(buttons):

    return {

        "type": "actions",

        "elements": buttons

    }