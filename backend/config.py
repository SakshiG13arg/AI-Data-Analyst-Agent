import os
from dotenv import load_dotenv

load_dotenv()

APP_NAME = "AI Data Analyst Agent"

UPLOAD_DIR = "data/uploads"
PROCESSED_DIR = "data/processed"
REPORT_DIR = "reports"

OLLAMA_BASE_URL = os.getenv(
    "OLLAMA_BASE_URL",
    "http://localhost:11434"
)

OLLAMA_MODEL = os.getenv(
    "OLLAMA_MODEL",
    "llama3.2"
)