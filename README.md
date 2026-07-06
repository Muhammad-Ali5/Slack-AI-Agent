# ImpactAI - Slack AI Agent

ImpactAI is a multi-agent AI assistant built around a FastAPI backend and a Slack-integrated frontend experience. It routes user requests to specialized agents for education, career, health, environment, and accessibility, and can enrich responses with conversation memory, Retrieval-Augmented Generation (RAG), and external tools such as Slack, GitHub, Google Drive, Notion, and Calendar.

This project combines:
- a LangGraph-based orchestration layer
- Gemini-powered reasoning for domain-specific agents
- persistent memory for conversations
- vector search over local documents with ChromaDB
- Slack event handling and real-time search
- optional MCP-style integrations for external productivity tools

---

## 1. Project Overview

ImpactAI is designed to act as a smart assistant for workplace and learning contexts. Users can ask questions in natural language, and the system automatically classifies the intent, selects the right specialist agent, uses relevant tools, and returns a contextual response.

### Core capabilities
- Intent detection and routing
- Specialized domain agents:
  - Education
  - Career
  - Health
  - Environment
  - Accessibility
- Conversation memory across sessions
- Document-based question answering using RAG
- Slack bot integration for app mentions and direct messages
- Tool selection for Slack, GitHub, Google Drive, Notion, and Calendar-related actions

---

## 2. Architecture

The project is organized into a backend service and a frontend/Slack layer.

### Backend
The backend is built with FastAPI and orchestrates the complete AI workflow.

Main components:
- FastAPI app entrypoint in backend/main.py
- LangGraph workflow setup in backend/graph/
- Specialized agents in backend/agents/
- Memory management in backend/memory/
- RAG pipeline in backend/rag/
- MCP tool integration in backend/mcp/
- Slack integration in backend/slack/
- Gemini LLM client in backend/llm/

### Frontend / Slack integration
The Slack app layer is implemented in frontend/slack_app/ and connects the bot experience to the backend logic.

---

## 3. Technology Stack

### Backend
- Python 3.10+
- FastAPI
- Pydantic
- LangGraph
- Google Gemini AI
- ChromaDB
- LangChain text splitters
- PyPDF
- Slack SDK / Slack Bolt
- python-dotenv
- Requests

### Frontend / Integration
- Slack Events API
- Slack Bolt for Python

---

## 4. Project Structure

```text
backend/
  agents/
    accessibility/
    career/
    education/
    environment/
    health/
  config/
  database/
  graph/
  llm/
  mcp/
  memory/
  rag/
  router/
  slack/
  tools/
  utils/
frontend/
  slack_app/
```

Key files:
- backend/main.py: FastAPI application entrypoint
- backend/agents/impact_agent.py: main orchestrator
- backend/graph/workflow.py: LangGraph execution wrapper
- backend/graph/builder.py: workflow graph construction
- backend/router/intent_router.py: intent classifier
- backend/memory/memory_manager.py: conversation memory wrapper
- backend/rag/rag_manager.py: RAG orchestration
- backend/mcp/mcp_manager.py: external tool routing
- backend/slack/slack_events.py: Slack event handling

---

## 5. Features in Detail

### Multi-agent routing
The system detects the likely intent of the incoming message and sends it to the most suitable specialist agent.

### Conversation memory
User and assistant messages are stored so later interactions can reuse context and provide more personalized responses.

### RAG document search
The project includes a lightweight RAG pipeline that can ingest PDFs and text files, split them into chunks, embed them, and retrieve relevant context for answering questions.

### MCP-style integrations
The tool layer can route requests to:
- GitHub
- Google Drive
- Notion
- Google Calendar
- Slack search

> Some of these integrations are currently implemented as placeholders or basic API wrappers and can be extended further.

### Slack support
The app can respond to:
- app mentions
- direct messages
- welcome messages for new channel members

---

## 6. Prerequisites

Before running the project, make sure you have:
- Python 3.10 or higher
- pip
- access to a Gemini API key
- a Slack app with bot token and signing secret

---

## 7. Installation

Clone the repository:

```bash
git clone <your-repo-url>
cd "slack ai agent"
```

Create and activate a virtual environment:

```bash
python -m venv .venv
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install fastapi uvicorn pydantic python-dotenv google-genai slack-sdk slack-bolt chromadb langgraph langchain-text-splitters pypdf requests
```

If you prefer using the local requirements file, make sure dependencies are added there as well.

---

## 8. Environment Variables

Create a .env file in the project root or in backend/ depending on your setup.

Example:

```env
GEMINI_API_KEY=your_gemini_api_key
SLACK_BOT_TOKEN=xoxb-your-slack-bot-token
SLACK_SIGNING_SECRET=your_slack_signing_secret
```

### Required variables
- GEMINI_API_KEY: required for Gemini-based agent responses
- SLACK_BOT_TOKEN: required for Slack bot functionality
- SLACK_SIGNING_SECRET: required for verifying Slack requests

---

## 9. Running the Application

### Start the FastAPI backend

From the project root:

```bash
cd backend
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Once started, the server will be available at:
- http://localhost:8000/
- http://localhost:8000/health
- http://localhost:8000/docs

### Test the API

You can test the chat endpoint with curl:

```bash
curl -X POST "http://localhost:8000/chat" \
  -H "Content-Type: application/json" \
  -d '{"message":"Explain machine learning in simple terms","user_id":"demo_user"}'
```

### Slack integration
Configure your Slack app to point to the Slack events endpoint and expose the bot to your workspace. The backend route for Slack is:

```text
POST /slack/events
```

---

## 10. API Endpoints

### GET /
Returns basic service information.

### GET /health
Returns health status.

### GET /version
Returns the current API version.

### POST /chat
Accepts a chat request and returns a structured AI response.

Example request body:

```json
{
  "message": "Help me prepare for a software engineering interview",
  "user_id": "user123"
}
```

Example response:

```json
{
  "success": true,
  "intent": "career",
  "agent": "Career Agent",
  "response": "Here is a structured answer...",
  "tool_output": {}
}
```

### POST /slack/events
Receives Slack events and forwards them into the agent pipeline.

---

## 11. Example Usage

### Education question
```json
{
  "message": "Explain neural networks step by step",
  "user_id": "student1"
}
```

### Career support
```json
{
  "message": "Help me write a resume summary for a data analyst role",
  "user_id": "jobseeker1"
}
```

### Slack search
```json
{
  "message": "Find messages about the launch plan in Slack",
  "user_id": "team1"
}
```

---

## 12. Notes on Current Implementation

The project is already structured as a functional prototype with the following status:
- core orchestration works through FastAPI + LangGraph
- specialized agents are wired and configurable
- memory and RAG pipelines are in place
- Slack integration is implemented
- some external MCP tools are scaffolded and can be expanded into full integrations

This makes the project suitable for:
- AI-powered assistants
- educational tutoring bots
- career coaching agents
- internal productivity copilots
- Slack-based assistance workflows

---

## 13. Roadmap

Possible next steps for the project:
- add real Google Drive API integration
- add full Notion API support
- add Google Calendar API support
- add authentication and user management
- add dashboard analytics and monitoring
- improve tool selection and fallback behavior
- add tests and CI/CD pipelines
- improve document upload handling and indexing

---

## 14. License

This project currently does not include a license file. If you plan to distribute or reuse it publicly, add an appropriate open-source license such as MIT or Apache 2.0.

---

## 15. Summary

ImpactAI is a flexible AI assistant platform that combines multiple intelligence layers into one experience:
- reasoning with Gemini
- workflow orchestration with LangGraph
- memory and RAG for personalization
- Slack integration for daily productivity
- external tool support for real-world workflows

It is a strong foundation for building a production-grade enterprise or team assistant.
