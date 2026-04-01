from __future__ import annotations

import json

from sqlalchemy.orm import Session

from app.database import crud
from app.memory.embedding_service import EmbeddingService
from app.memory.vector_store import VectorStore


CONTENT_OPENERS = {
    "blog": "This article breaks the topic into a clear practical roadmap.",
    "youtube_script": "Hook: if you want a sharper result faster, this script is built to keep attention high.",
    "essay": "Every strong essay starts with a grounded argument and a clear emotional throughline.",
    "autobiography": "A memorable autobiography connects personal milestones to the lessons they shaped.",
    "linkedin_post": "The best LinkedIn posts feel personal, specific, and directly useful.",
}


class WritingAgent:
    def __init__(self) -> None:
        self.embedding_service = EmbeddingService()
        self.vector_store = VectorStore()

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
        opener = CONTENT_OPENERS.get(content_type, CONTENT_OPENERS["blog"])
        headline = f"{topic.title()}: A {tone.title()} {content_type.replace('_', ' ').title()} Blueprint"
        outline = [
            f"Why {topic} matters now",
            "The core problem or tension",
            "A framework the reader can actually use",
            "A closing takeaway with action steps",
        ]
        body = "\n\n".join(
            [
                opener,
                f"When people search for {topic}, they usually want clarity, confidence, and a practical next move.",
                f"The strongest {content_type.replace('_', ' ')} uses a {tone} voice, real-world examples, and a structure that rewards the reader quickly.",
                "Close by giving the audience a single action they can take in the next 24 hours.",
            ]
        )
        bullets = [
            f"Focus on one clear promise around {topic}.",
            "Use vivid examples instead of abstract claims.",
            "End with a direct invitation to act or respond.",
        ]
        payload = {
            "headline": headline,
            "outline": outline,
            "body": body,
            "bullet_points": bullets if include_bullets else [],
            "tone": tone,
            "content_type": content_type,
        }
        row = crud.record_generated_content(
            db,
            user_id=user_id,
            content_type=content_type,
            topic=topic,
            content=json.dumps(payload),
        )
        embedding = self.embedding_service.build_embedding(f"{headline} {body}")
        self.vector_store.save(db, content_id=row.id, content_type=content_type, embedding=embedding)
        crud.create_agent_log(
            db,
            user_id=user_id,
            agent_name="writing_agent",
            task=f"generate_{content_type}",
            result=f"Generated {content_type} for {topic}",
        )
        crud.create_notification(
            db,
            user_id,
            "Writing draft ready",
            f"The writing agent created a {content_type.replace('_', ' ')} draft for '{topic}'.",
        )
        return payload

    def auto_ideas(self, topic: str) -> list[str]:
        return [
            f"The 2026 playbook for {topic}",
            f"7 mistakes creators make with {topic}",
            f"How beginners can turn {topic} into a repeatable system",
            f"A founder-style breakdown of {topic}",
        ]
