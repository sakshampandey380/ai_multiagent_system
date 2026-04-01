from __future__ import annotations

from sqlalchemy import create_engine, text
from sqlalchemy.orm import declarative_base, sessionmaker

from app.config import PRIMARY_DATABASE_URL, SQLITE_DATABASE_URL


def _build_engine(database_url: str):
    connect_args = {"check_same_thread": False} if database_url.startswith("sqlite") else {}
    engine = create_engine(
        database_url,
        future=True,
        pool_pre_ping=True,
        connect_args=connect_args,
    )
    with engine.connect() as connection:
        connection.execute(text("SELECT 1"))
    return engine


try:
    engine = _build_engine(PRIMARY_DATABASE_URL)
    ACTIVE_DATABASE_URL = PRIMARY_DATABASE_URL
except Exception:
    engine = _build_engine(SQLITE_DATABASE_URL)
    ACTIVE_DATABASE_URL = SQLITE_DATABASE_URL

SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False, future=True)
Base = declarative_base()
