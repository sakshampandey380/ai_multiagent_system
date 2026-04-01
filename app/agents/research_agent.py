from __future__ import annotations

import json

from sqlalchemy.orm import Session

from app.database import crud
from app.memory.embedding_service import EmbeddingService
from app.memory.vector_store import VectorStore
from app.tools.google_search import search_topic
from app.tools.trend_analyzer import detect_trends, score_topic


class ResearchAgent:
    def __init__(self) -> None:
        self.embedding_service = EmbeddingService()
        self.vector_store = VectorStore()

    def run(self, db: Session, *, user_id: int, topic: str, mode: str = "manual") -> dict:
        search_results = search_topic(topic)
        matched_trends = detect_trends(topic)
        trend_score = score_topic(topic)
        summary = (
            f"{topic.title()} is strongest when positioned around a clear outcome, "
            f"a visible audience pain point, and a format that can travel across social, blog, and script content."
        )
        next_steps = [
            "Lead with a high-urgency hook that names the transformation.",
            "Use one proof point or example to make the topic believable.",
            "Turn the same angle into one blog, one script, and one short post series.",
        ]
        sources = json.dumps(search_results)
        history = crud.record_research(db, user_id=user_id, topic=topic, sources=sources, summary=summary)
        embedding = self.embedding_service.build_embedding(f"{topic} {summary}")
        self.vector_store.save(db, content_id=history.id, content_type="research", embedding=embedding)
        crud.create_agent_log(
            db,
            user_id=user_id,
            agent_name="research_agent",
            task=f"{mode}_research",
            result=f"Completed research for {topic}",
        )
        crud.create_notification(
            db,
            user_id,
            "Research ready",
            f"The research agent prepared a ranked insight pack for '{topic}'.",
        )
        return {
            "topic": topic,
            "mode": mode,
            "trend_score": trend_score,
            "summary": summary,
            "next_steps": next_steps,
            "sources": search_results,
            "matched_trends": matched_trends,
            "history_id": history.id,
        }

    def auto_discover(self, db: Session, *, user_id: int, niche: str = "") -> dict:
        prompt = niche or "creator productivity"
        payload = self.run(db, user_id=user_id, topic=prompt, mode="auto")
        payload["auto_topics"] = detect_trends(prompt, limit=4)
        return payload
