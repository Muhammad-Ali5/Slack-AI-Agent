from graph.state import GraphState

from router.intent_router import detect_intent


# ============================================
# USER INPUT NODE
# ============================================

def user_input_node(state: GraphState) -> GraphState:
    """
    Receives the user message.
    """

    print("\n========== USER INPUT ==========")
    print(state["message"])
    print("================================\n")

    return state


# ============================================
# ROUTER NODE
# ============================================

def router_node(state: GraphState) -> GraphState:
    """
    Detect which specialized agent
    should handle the request.
    """

    intent = detect_intent(state["message"])

    state["intent"] = intent

    print("\n========== ROUTER ==========")
    print(f"Detected Intent : {intent}")
    print("============================\n")

    return state