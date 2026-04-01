from __future__ import annotations

import os
from pathlib import Path


APP_DIR = Path(__file__).resolve().parent
BASE_DIR = APP_DIR.parent
STATIC_DIR = APP_DIR / "static"
TEMPLATE_DIR = APP_DIR / "templates"

SECRET_KEY = os.getenv("APP_SECRET_KEY", "change-this-secret-in-production")
SESSION_NAME = "ai_multiagent_session"

PRIMARY_DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "mysql+pymysql://root:@127.0.0.1/ai_multiagent_system",
)
SQLITE_DATABASE_URL = f"sqlite:///{(BASE_DIR / 'ai_multiagent_system.db').as_posix()}"

LLM_API_URL = os.getenv("LLM_API_URL", "").strip()
LLM_API_KEY = os.getenv("LLM_API_KEY", "").strip()
LLM_MODEL = os.getenv("LLM_MODEL", "gpt-4o-mini")

APP_NAME = "AstraFlow Multi-Agent Studio"
DEFAULT_TIMEZONE = os.getenv("APP_TIMEZONE", "Asia/Calcutta")
