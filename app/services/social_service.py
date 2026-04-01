from __future__ import annotations

from sqlalchemy.orm import Session

from app.agents.social_media_agent import SocialMediaAgent
from app.database import crud


class SocialService:
    def __init__(self) -> None:
        self.agent = SocialMediaAgent()

    def analyze(
        self,
        db: Session,
        *,
        user_id: int,
        niche: str,
        platforms: list[str],
        social_links: dict[str, str],
        goal: str,
    ) -> dict:
        return self.agent.analyze(
            db,
            user_id=user_id,
            niche=niche,
            platforms=platforms,
            social_links=social_links,
            goal=goal,
        )

    def trends(self, db: Session) -> list[dict]:
        return [
            {
                "platform": row.platform,
                "topic": row.topic,
                "popularity_score": row.popularity_score,
                "trend_source": row.trend_source,
            }
            for row in crud.list_trends(db, limit=20)
        ]
