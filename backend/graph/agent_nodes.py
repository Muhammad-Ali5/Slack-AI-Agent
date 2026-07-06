"""
agent_nodes.py

LangGraph Specialized Agent Nodes.

Each node is responsible ONLY for selecting
which specialized agent should handle the request.

The actual AI response is generated later
inside response_node.py after Memory, RAG,
and Tool Selection have completed.
"""

from graph.state import GraphState


# ==========================================================
# Generic Agent Selector
# ==========================================================

def select_agent(
    state: GraphState,
    agent_name: str
) -> GraphState:
    """
    Select the specialized agent.

    No Gemini call.
    No RAG call.
    No Memory processing.
    """

    print(f"\n========== {agent_name.upper()} ==========")

    state["agent"] = agent_name

    print(f"Selected Agent : {agent_name}")

    return state


# ==========================================================
# Education Node
# ==========================================================

def education_node(state: GraphState) -> GraphState:

    return select_agent(
        state,
        "Education Agent"
    )


# ==========================================================
# Career Node
# ==========================================================

def career_node(state: GraphState) -> GraphState:

    return select_agent(
        state,
        "Career Agent"
    )


# ==========================================================
# Health Node
# ==========================================================

def health_node(state: GraphState) -> GraphState:

    return select_agent(
        state,
        "Health Agent"
    )


# ==========================================================
# Environment Node
# ==========================================================

def environment_node(state: GraphState) -> GraphState:

    return select_agent(
        state,
        "Environment Agent"
    )


# ==========================================================
# Accessibility Node
# ==========================================================

def accessibility_node(state: GraphState) -> GraphState:

    return select_agent(
        state,
        "Accessibility Agent"
    )