"""
Configuration file for Soccer RAG Chatbot
Customize these settings to adjust the chatbot behavior
"""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# OpenAI Configuration
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
DEFAULT_MODEL = "gpt-3.5-turbo"
DEFAULT_TEMPERATURE = 0.7
DEFAULT_MAX_TOKENS = 500

# Vector Database Configuration
CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200
RETRIEVER_K = 5  # Number of documents to retrieve

# Document Processing
SUPPORTED_FILE_TYPES = ['.txt', '.pdf', '.csv', '.md']
MAX_FILE_SIZE_MB = 50

# Web Scraping
REQUEST_TIMEOUT = 10
MAX_WIKIPEDIA_URLS = 5

# UI Configuration
DEFAULT_LAYOUT = "wide"
SIDEBAR_STATE = "expanded"
PAGE_TITLE = "⚽ Soccer RAG Chatbot"
PAGE_ICON = "⚽"

# Knowledge Sources
DEFAULT_KNOWLEDGE_SOURCE = "Official Rules Only"
WIKIPEDIA_OPTION = "Include Wikipedia Content"

# Chat Configuration
MAX_MESSAGE_HISTORY = 100
ENABLE_SOURCE_DISPLAY = True
ENABLE_SUGGESTIONS = True

# Performance Settings
ENABLE_CACHING = True
CACHE_TTL = 3600  # 1 hour
ENABLE_LOGGING = True
LOG_LEVEL = "INFO"

# Soccer-specific Settings
DEFAULT_SOCCER_TOPICS = [
    "rules", "players", "teams", "tournaments", "history",
    "tactics", "skills", "equipment", "refereeing", "technology"
]

# Sample Questions for Suggestions
SAMPLE_QUESTIONS = [
    "What are the basic rules of soccer?",
    "How does the offside rule work?",
    "What is a penalty kick?",
    "How long does a soccer match last?",
    "What equipment do players need?",
    "How does VAR work?",
    "What are the major soccer leagues?",
    "How do substitutions work?",
    "Who are the greatest soccer players?",
    "What are the main soccer formations?",
    "How does the World Cup work?",
    "What is the difference between direct and indirect free kicks?"
]

# Error Messages
ERROR_MESSAGES = {
    "no_api_key": "OpenAI API key not found. Please set OPENAI_API_KEY in your .env file.",
    "api_error": "Error communicating with OpenAI API. Please check your key and internet connection.",
    "loading_error": "Error loading soccer knowledge. Please try again.",
    "chat_error": "Error processing your question. Please try rephrasing it.",
    "no_knowledge": "Soccer knowledge not loaded. Please wait or reload the knowledge base."
}

# Success Messages
SUCCESS_MESSAGES = {
    "knowledge_loaded": "✅ Soccer knowledge loaded successfully!",
    "knowledge_reloaded": "✅ Knowledge base reloaded successfully!",
    "memory_cleared": "🧹 Conversation memory cleared!",
    "env_created": "✅ Environment file created successfully!"
}

# File Paths
DATA_DIR = "data"
DOCS_DIR = "docs"
SRC_DIR = "src"
TESTS_DIR = "tests"
CHROMA_DIR = "data/chroma_db"

# Ensure directories exist
for directory in [DATA_DIR, DOCS_DIR, SRC_DIR, TESTS_DIR, CHROMA_DIR]:
    os.makedirs(directory, exist_ok=True)
