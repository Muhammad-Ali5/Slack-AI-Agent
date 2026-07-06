"""
tool_node.py

Executes external tools (RAG, MCP, Slack RTS)
before generating the final AI response.
"""

from graph.state import GraphState

from tools.tool_selector import ToolSelector

from rag.rag_manager import RAGManager

from mcp.mcp_manager import MCPManager

from slack.slack_search import SlackSearch

from utils.logger import logger


# ==========================================================
# Initialize Services
# ==========================================================

tool_selector = ToolSelector()

rag_manager = RAGManager()

mcp_manager = MCPManager()

slack_search = SlackSearch()


# ==========================================================
# Tool Node
# ==========================================================

def tool_node(state: GraphState) -> GraphState:

    logger.info("=" * 60)
    logger.info("TOOL NODE STARTED")

    query = state["message"]

    tools = tool_selector.select_tools(query)

    state["retrieved_documents"] = []

    state["tool_output"] = {}

    # ======================================================
    # Execute Selected Tools
    # ======================================================

    for tool in tools:

        logger.info(f"Executing Tool : {tool}")

        # --------------------------------------------------
        # RAG
        # --------------------------------------------------

        if tool == "rag":

            documents = rag_manager.retrieve(query)

            state["retrieved_documents"] = documents

        # --------------------------------------------------
        # GitHub MCP
        # --------------------------------------------------

        elif tool == "github":

            state["tool_output"]["github"] = (

                mcp_manager.execute(

                    "github",

                    query

                )

            )

        # --------------------------------------------------
        # Google Drive MCP
        # --------------------------------------------------

        elif tool == "google_drive":

            state["tool_output"]["google_drive"] = (

                mcp_manager.execute(

                    "google_drive",

                    query

                )

            )

        # --------------------------------------------------
        # Calendar MCP
        # --------------------------------------------------

        elif tool == "calendar":

            state["tool_output"]["calendar"] = (

                mcp_manager.execute(

                    "calendar",

                    query

                )

            )

        # --------------------------------------------------
        # Notion MCP
        # --------------------------------------------------

        elif tool == "notion":

            state["tool_output"]["notion"] = (

                mcp_manager.execute(

                    "notion",

                    query

                )

            )

        # --------------------------------------------------
        # Slack RTS
        # --------------------------------------------------

        elif tool == "slack_rts":

            state["tool_output"]["slack"] = (

                slack_search.run(query)

            )

    logger.info(f"Selected Tools : {tools}")

    logger.info("TOOL NODE FINISHED")

    logger.info("=" * 60)

    return state