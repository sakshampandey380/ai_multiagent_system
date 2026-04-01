from __future__ import annotations

from sqlalchemy.orm import Session

from app.agents.research_agent import ResearchAgent
from app.agents.social_media_agent import SocialMediaAgent
from app.agents.writing_agent import WritingAgent


class OrchestratorAgent:
    def __init__(self) -> None:
        self.research_agent = ResearchAgent()
        self.writing_agent = WritingAgent()
        self.social_agent = SocialMediaAgent()

    def launch_journey(self, db: Session, *, user_id: int, niche: str = "") -> dict:
        research = self.research_agent.auto_discover(db, user_id=user_id, niche=niche)
        social = self.social_agent.analyze(
            db,
            user_id=user_id,
            niche=niche or "creator growth",
            platforms=["LinkedIn", "X", "YouTube"],
            social_links={},
            goal="discover the highest-conviction content angles",
        )
        writing = self.writing_agent.generate(
            db,
            user_id=user_id,
            topic=niche or research["topic"],
            content_type="blog",
            tone="confident",
            include_bullets=True,
        )
        return {
            "research": research,
            "social": social,
            "writing": writing,
        }
