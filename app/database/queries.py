from __future__ import annotations

from sqlalchemy import desc, func, select
from sqlalchemy.orm import Session

from app.database.models import AgentLog, Email, GeneratedContent, Notification, ResearchHistory, User


def dashboard_counts(db: Session, user_id: int) -> dict[str, int]:
    return {
        "research_runs": db.scalar(
            select(func.count(ResearchHistory.id)).where(ResearchHistory.user_id == user_id)
        )
        or 0,
        "content_items": db.scalar(
            select(func.count(GeneratedContent.id)).where(GeneratedContent.user_id == user_id)
        )
        or 0,
        "email_items": db.scalar(select(func.count(Email.id)).where(Email.user_id == user_id)) or 0,
        "unread_notifications": db.scalar(
            select(func.count(Notification.id)).where(Notification.user_id == user_id, Notification.is_read.is_(False))
        )
        or 0,
    }


def recent_agent_logs(db: Session, user_id: int, limit: int = 8) -> list[AgentLog]:
    stmt = (
        select(AgentLog)
        .where(AgentLog.user_id == user_id)
        .order_by(desc(AgentLog.created_at))
        .limit(limit)
    )
    return list(db.execute(stmt).scalars())


def user_count(db: Session) -> int:
    return db.scalar(select(func.count(User.id))) or 0
