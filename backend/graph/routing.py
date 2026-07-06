from graph.state import GraphState


def route_intent(state: GraphState) -> str:
    """
    Route the request to the appropriate LangGraph node.
    """

    routes = {
        "education": "education",
        "career": "career",
        "health": "health",
        "environment": "environment",
        "accessibility": "accessibility",
    }

    return routes.get(state["intent"], "education")