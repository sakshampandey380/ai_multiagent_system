from __future__ import annotations

from sqlalchemy.orm import Session

from app.agents.research_agent import ResearchAgent
from app.database import crud


class ResearchService:
    def __init__(self) -> None:
        self.agent = ResearchAgent()

    def run(self, db: Session, *, user_id: int, topic: str, mode: str = "manual") -> dict:
        return self.agent.run(db, user_id=user_id, topic=topic, mode=mode)

    def auto_discover(self, db: Session, *, user_id: int, niche: str = "") -> dict:
        return self.agent.auto_discover(db, user_id=user_id, niche=niche)

    def history(self, db: Session, *, user_id: int) -> list[dict]:
        return [
            {
                "id": item.id,
                "topic": item.topic,
                "summary": item.summary,
                "created_at": item.created_at.isoformat(),
            }
            for item in crud.list_research_history(db, user_id=user_id)
        ]
