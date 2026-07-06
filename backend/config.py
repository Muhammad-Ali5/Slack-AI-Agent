"""
config.py

Central configuration for ImpactAI.
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# ==========================================================
# Load Environment Variables
# ==========================================================

load_dotenv()

# ==========================================================
# Base Directories
# ==========================================================

BASE_DIR = Path(__file__).resolve().parent

DATABASE_DIR = BASE_DIR / "database"

CHROMA_DB_DIR = DATABASE_DIR / "chroma_db"

MEMORY_DB_DIR = DATABASE_DIR / "memory"

DOCUMENTS_DIR = BASE_DIR / "documents"

LOGS_DIR = BASE_DIR / "logs"

UPLOAD_DIR = BASE_DIR / "uploads"

# ==========================================================
# Gemini
# ==========================================================

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

GEMINI_MODEL = "gemini-1.5-flash"

# ==========================================================
# Conversation Memory
# ==========================================================

MAX_MEMORY_MESSAGES = 10

# ==========================================================
# RAG
# ==========================================================

EMBEDDING_MODEL = "all-MiniLM-L6-v2"

CHUNK_SIZE = 1000

CHUNK_OVERLAP = 200

TOP_K_RESULTS = 5

# ==========================================================
# FastAPI
# ==========================================================

PROJECT_NAME = "ImpactAI"

VERSION = "3.0.0"

DESCRIPTION = "Enterprise Multi-Agent AI Platform"

# ==========================================================
# Logging
# ==========================================================

LOG_LEVEL = "INFO"

# ==========================================================
# Slack
# ==========================================================

SLACK_BOT_TOKEN = os.getenv("SLACK_BOT_TOKEN")

SLACK_SIGNING_SECRET = os.getenv("SLACK_SIGNING_SECRET")

# ==========================================================
# MCP
# ==========================================================

ENABLE_MCP = True

# ==========================================================
# RAG
# ==========================================================

ENABLE_RAG = True

# ==========================================================
# Conversation Memory
# ==========================================================

ENABLE_MEMORY = True