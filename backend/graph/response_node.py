"""
response_node.py

Generates the final AI response after
Memory + RAG + MCP execution.
"""

from graph.state import GraphState

from agents.education.agent import EducationAgent
from agents.career.agent import CareerAgent
from agents.health.agent import HealthAgent
from agents.environment.agent import EnvironmentAgent
from agents.accessibility.agent import AccessibilityAgent

from utils.logger import logger


# ==========================================================
# Agent Registry
# ==========================================================

AGENT_REGISTRY = {

    "Education Agent": EducationAgent,

    "Career Agent": CareerAgent,

    "Health Agent": HealthAgent,

    "Environment Agent": EnvironmentAgent,

    "Accessibility Agent": AccessibilityAgent,

}


# ==========================================================
# Response Node
# ==========================================================

def response_node(state: GraphState) -> GraphState:
    """
    Generate the final AI response.

    Context Sources:
    - Conversation Memory
    - Retrieved Documents (RAG)
    - MCP Tool Output
    """

    logger.info("=" * 60)
    logger.info("RESPONSE NODE STARTED")

    try:

        # ------------------------------------------------------
        # Agent Selection
        # ------------------------------------------------------

        agent_name = state["agent"]

        agent_class = AGENT_REGISTRY.get(agent_name)

        if agent_class is None:

            raise ValueError(f"Unknown Agent: {agent_name}")

        agent = agent_class()

        logger.info(f"Selected Agent : {agent_name}")

        # ------------------------------------------------------
        # Generate Response
        # ------------------------------------------------------

        response = agent.run(

            query=state["message"],

            conversation_history=state.get(

                "conversation_history",

                []

            ),

            retrieved_documents=state.get(

                "retrieved_documents",

                []

            ),

            tool_output=state.get(

                "tool_output",

                {}

            ),

        )

        # ------------------------------------------------------
        # Update State
        # ------------------------------------------------------

        state["response"] = response

        state["success"] = True

        state["error"] = None

        logger.info("Response Generated Successfully")

    except Exception as e:

        logger.exception("Response Node Failed")

        state["response"] = (
            "Sorry, I couldn't generate a response."
        )

        state["success"] = False

        state["error"] = str(e)

    logger.info("RESPONSE NODE FINISHED")
    logger.info("=" * 60)

    return state