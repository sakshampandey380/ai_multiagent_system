from __future__ import annotations

import json

from sqlalchemy.orm import Session

from app.agents.writing_agent import WritingAgent
from app.database import crud


class ContentService:
    def __init__(self) -> None:
        self.agent = WritingAgent()

    def generate(
        self,
        db: Session,
        *,
        user_id: int,
        topic: str,
        content_type: str,
        tone: str,
        include_bullets: bool,
    ) -> dict:
        return self.agent.generate(
            db,
            user_id=user_id,
            topic=topic,
            content_type=content_type,
            tone=tone,
            include_bullets=include_bullets,
        )

    def history(self, db: Session, *, user_id: int) -> list[dict]:
        rows = crud.list_generated_content(db, user_id=user_id)
        payload = []
        for row in rows:
            try:
                content = json.loads(row.content)
            except Exception:
                content = {"body": row.content}
            payload.append(
                {
                    "id": row.id,
                    "topic": row.topic,
                    "content_type": row.content_type,
                    "headline": content.get("headline", row.topic),
                    "created_at": row.created_at.isoformat(),
                }
            )
        return payload
