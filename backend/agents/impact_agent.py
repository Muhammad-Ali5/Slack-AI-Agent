"""
impact_agent.py

Main Orchestrator of ImpactAI.
"""

from graph.workflow import ImpactGraph
from memory.memory_manager import MemoryManager
from utils.logger import logger


class ImpactAgent:
    """
    Main Orchestrator of ImpactAI.

    Responsibilities:
    - Authentication (Future)
    - Conversation Memory
    - LangGraph Workflow
    - Logging
    - Response Management
    """

    def __init__(self):

        self.graph = ImpactGraph()
        self.memory = MemoryManager()

        logger.info("ImpactAgent initialized.")

    # ==========================================================
    # Execute Complete AI Workflow
    # ==========================================================

    def run(
        self,
        message: str,
        user_id: str = "guest",
    ) -> dict:

        logger.info("=" * 70)
        logger.info("ImpactAI Execution Started")
        logger.info(f"User ID : {user_id}")
        logger.info(f"Message : {message}")

        try:

            # ==================================================
            # Authentication (Future)
            # ==================================================

            # authenticate(user_id)

            # ==================================================
            # Load Conversation Memory
            # ==================================================

            conversation_history = self.memory.get_recent_memory(
                user_id=user_id,
                limit=10,
            )

            logger.info(
                f"Conversation History Loaded : {len(conversation_history)} messages"
            )

            # ==================================================
            # Save User Message
            # ==================================================

            self.memory.save_user_message(
                user_id=user_id,
                message=message,
            )

            logger.info("User message saved.")

            # ==================================================
            # Execute LangGraph
            # ==================================================

            result = self.graph.run(
                message=message,
                user_id=user_id,
                conversation_history=conversation_history,
            )

            logger.info("LangGraph execution completed.")

            # ==================================================
            # Save Assistant Response
            # ==================================================

            if result.get("success", False):

                self.memory.save_assistant_message(
                    user_id=user_id,
                    message=result["response"],
                )

                logger.info("Assistant response saved.")

            logger.info("ImpactAI Execution Finished")
            logger.info("=" * 70)

            return result

        except Exception as e:

            logger.exception("ImpactAI Execution Failed")

            return {

                "success": False,

                "intent": None,

                "agent": None,

                "response": "An unexpected error occurred while processing your request.",

                "tool_output": {},

                "error": str(e),

            }