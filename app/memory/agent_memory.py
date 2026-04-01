from __future__ import annotations

import json

from sqlalchemy.orm import Session

from app.database.crud import fetch_recent_memories, store_agent_memory


class AgentMemoryStore:
    def remember(self, db: Session, *, agent_name: str, memory_key: str, memory_value) -> None:
        store_agent_memory(
            db,
            agent_name=agent_name,
            memory_key=memory_key,
            memory_value=memory_value,
        )

    def recent(self, db: Session, *, agent_name: str, limit: int = 5) -> list[dict]:
        items = fetch_recent_memories(db, agent_name=agent_name, limit=limit)
        payload = []
        for item in items:
            try:
                value = json.loads(item.memory_value)
            except Exception:
                value = item.memory_value
            payload.append(
                {
                    "key": item.memory_key,
                    "value": value,
                    "created_at": item.created_at.isoformat(),
                }
            )
        return payload
