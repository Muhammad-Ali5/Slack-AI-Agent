"""
state.py

Shared LangGraph state for ImpactAI.
"""

from typing import TypedDict, Optional, Dict, Any, List


class GraphState(TypedDict):
    """
    Shared state used across the entire LangGraph workflow.
    Every node can read and update this state.
    """

    # ==========================================================
    # User Information
    # ==========================================================

    user_id: str

    message: str

    # ==========================================================
    # Routing
    # ==========================================================

    intent: str

    agent: str

    # ==========================================================
    # AI Response
    # ==========================================================

    response: str

    # ==========================================================
    # Conversation Memory
    # ==========================================================

    conversation_history: List[Dict[str, str]]

    # ==========================================================
    # RAG
    # ==========================================================

    retrieved_documents: List[str]

    # ==========================================================
    # MCP / External Tools
    # ==========================================================

    tool_output: Dict[str, Any]

    # ==========================================================
    # Execution Status
    # ==========================================================

    success: bool

    error: Optional[str]