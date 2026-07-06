"""
main.py

ImpactAI Backend API
"""

from typing import Optional

from fastapi import FastAPI, HTTPException, Request
from pydantic import BaseModel

from agents.impact_agent import ImpactAgent
from slack.slack_events import get_handler
from utils.logger import logger

# ==========================================================
# FastAPI Configuration
# ==========================================================

app = FastAPI(
    title="ImpactAI API",
    description="""
Enterprise Multi-Agent AI Platform

Features:
• LangGraph Workflow
• Gemini AI
• Conversation Memory
• RAG
• MCP Integration
• Slack Integration
""",
    version="3.0.0",
)

# ==========================================================
# Initialize Services
# ==========================================================

impact_agent = ImpactAgent()

slack_handler = get_handler()

# ==========================================================
# Request Model
# ==========================================================

class ChatRequest(BaseModel):

    message: str

    user_id: Optional[str] = "guest"


# ==========================================================
# Response Model
# ==========================================================

class ChatResponse(BaseModel):

    success: bool

    intent: Optional[str]

    agent: Optional[str]

    response: str

    tool_output: dict

    error: Optional[str] = None


# ==========================================================
# Startup
# ==========================================================

@app.on_event("startup")
async def startup():

    logger.info("=" * 70)
    logger.info("ImpactAI Backend Started")
    logger.info("=" * 70)


# ==========================================================
# Shutdown
# ==========================================================

@app.on_event("shutdown")
async def shutdown():

    logger.info("=" * 70)
    logger.info("ImpactAI Backend Stopped")
    logger.info("=" * 70)


# ==========================================================
# Home
# ==========================================================

@app.get("/")
def home():

    return {

        "project": "ImpactAI",

        "version": "3.0.0",

        "framework": "LangGraph",

        "status": "Running",

        "message": "ImpactAI Backend is Running 🚀"

    }


# ==========================================================
# Health Check
# ==========================================================

@app.get("/health")
def health():

    return {

        "status": "healthy",

        "service": "ImpactAI",

        "version": "3.0.0"

    }


# ==========================================================
# Version
# ==========================================================

@app.get("/version")
def version():

    return {

        "version": "3.0.0"

    }


# ==========================================================
# Chat Endpoint
# ==========================================================

@app.post(
    "/chat",
    response_model=ChatResponse
)
def chat(request: ChatRequest):

    logger.info(f"New Chat Request | User: {request.user_id}")

    try:

        result = impact_agent.run(

            message=request.message,

            user_id=request.user_id

        )

        logger.info("Chat Request Completed Successfully")

        return result

    except Exception as e:

        logger.exception("Chat Endpoint Failed")

        raise HTTPException(

            status_code=500,

            detail=str(e)

        )


# ==========================================================
# Slack Events API
# ==========================================================

@app.post("/slack/events")
async def slack_events(request: Request):

    return await slack_handler.handle(request)


# ==========================================================
# Future APIs
# ==========================================================

# POST /upload
# POST /mcp/tools
# GET  /memory
# GET  /analytics
# GET  /logs