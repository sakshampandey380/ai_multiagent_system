from __future__ import annotations

from sqlalchemy.orm import Session

from app.memory.agent_memory import AgentMemoryStore


class MemoryAgent:
    def __init__(self) -> None:
        self.store = AgentMemoryStore()

    def remember(self, db: Session, *, agent_name: str, memory_key: str, memory_value) -> None:
        self.store.remember(
            db,
            agent_name=agent_name,
            memory_key=memory_key,
            memory_value=memory_value,
        )

    def recent(self, db: Session, *, agent_name: str, limit: int = 5) -> list[dict]:
        return self.store.recent(db, agent_name=agent_name, limit=limit)
