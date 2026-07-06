"""
builder.py

Builds the complete ImpactAI LangGraph workflow.
"""

from langgraph.graph import StateGraph, END

from graph.state import GraphState
from graph.routing import route_intent

from graph.nodes import (
    user_input_node,
    router_node,
)

from graph.agent_nodes import (
    education_node,
    career_node,
    health_node,
    environment_node,
    accessibility_node,
)

from graph.tool_node import tool_node
from graph.response_node import response_node

from utils.logger import logger


def build_graph():
    """
    Build and compile the complete ImpactAI LangGraph workflow.

    Workflow:

        User Input
             │
             ▼
        Intent Router
             │
             ▼
      Specialized Agent
             │
             ▼
         Tool Node
             │
             ▼
       Response Node
             │
             ▼
             END
    """

    logger.info("Building ImpactAI LangGraph Workflow...")

    workflow = StateGraph(GraphState)

    # ==========================================================
    # Core Nodes
    # ==========================================================

    workflow.add_node("user_input", user_input_node)
    workflow.add_node("router", router_node)

    # ==========================================================
    # Specialized Agents
    # ==========================================================

    workflow.add_node("education", education_node)
    workflow.add_node("career", career_node)
    workflow.add_node("health", health_node)
    workflow.add_node("environment", environment_node)
    workflow.add_node("accessibility", accessibility_node)

    # ==========================================================
    # Tool Execution
    # ==========================================================

    workflow.add_node("tool_node", tool_node)

    # ==========================================================
    # Final Response
    # ==========================================================

    workflow.add_node("response_node", response_node)

    # ==========================================================
    # Entry Point
    # ==========================================================

    workflow.set_entry_point("user_input")

    # ==========================================================
    # Initial Flow
    # ==========================================================

    workflow.add_edge(
        "user_input",
        "router"
    )

    # ==========================================================
    # Intent Routing
    # ==========================================================

    workflow.add_conditional_edges(

        "router",

        route_intent,

        {

            "education": "education",

            "career": "career",

            "health": "health",

            "environment": "environment",

            "accessibility": "accessibility",

        }

    )

    # ==========================================================
    # Every Agent Executes Tool Node
    # ==========================================================

    for agent in [

        "education",

        "career",

        "health",

        "environment",

        "accessibility",

    ]:

        workflow.add_edge(

            agent,

            "tool_node"

        )

    # ==========================================================
    # Tool Node → Response Node
    # ==========================================================

    workflow.add_edge(

        "tool_node",

        "response_node"

    )

    # ==========================================================
    # Finish Workflow
    # ==========================================================

    workflow.add_edge(

        "response_node",

        END

    )

    logger.info("ImpactAI LangGraph Built Successfully.")

    return workflow.compile()