"""
workflow.py

ImpactAI LangGraph Workflow Manager.
"""

from graph.builder import build_graph
from graph.state import GraphState


class ImpactGraph:
    """
    Executes the complete LangGraph workflow.

    Responsibilities:
    - Initialize graph state
    - Execute LangGraph
    - Handle execution errors
    - Return standardized response
    """

    def __init__(self):

        self.graph = build_graph()

    # ==========================================================
    # Execute Workflow
    # ==========================================================

    def run(
        self,
        message: str,
        user_id: str,
        conversation_history: list | None = None,
    ) -> dict:

        print("\n" + "=" * 60)
        print("LANGGRAPH WORKFLOW STARTED")
        print("=" * 60)

        try:

            # --------------------------------------------------
            # Initial State
            # --------------------------------------------------

            initial_state: GraphState = {

                "user_id": user_id,

                "message": message,

                "intent": "",

                "agent": "",

                "response": "",

                "conversation_history": conversation_history or [],

                "retrieved_documents": [],

                "tool_output": {},

                "success": True,

                "error": None,

            }

            # --------------------------------------------------
            # Execute Graph
            # --------------------------------------------------

            result = self.graph.invoke(initial_state)

            print("=" * 60)
            print("LANGGRAPH WORKFLOW FINISHED")
            print("=" * 60)

            # --------------------------------------------------
            # Standard Response
            # --------------------------------------------------

            return {

                "success": result.get("success", True),

                "intent": result.get("intent"),

                "agent": result.get("agent"),

                "response": result.get("response"),

                "tool_output": result.get("tool_output", {}),

            }

        except Exception as e:

            print("=" * 60)
            print("LANGGRAPH ERROR")
            print(str(e))
            print("=" * 60)

            return {

                "success": False,

                "intent": None,

                "agent": None,

                "response": "An unexpected error occurred while processing your request.",

                "tool_output": {},

                "error": str(e),

            }