from __future__ import annotations

import json
from typing import Any

from sqlalchemy import desc, select
from sqlalchemy.orm import Session

from app.database.models import (
    AgentLog,
    AgentMemory,
    ApiKey,
    ChatHistory,
    Email,
    EmailReply,
    GeneratedContent,
    Notification,
    ResearchHistory,
    SocialTrend,
    User,
    UserProfile,
    VectorEmbedding,
)


def get_user_by_email(db: Session, email: str) -> User | None:
    return db.execute(select(User).where(User.email == email)).scalar_one_or_none()


def create_user(db: Session, *, name: str, email: str, password_hash: str) -> User:
    user = User(name=name, email=email, password_hash=password_hash, role="user")
    db.add(user)
    db.flush()
    db.add(UserProfile(user_id=user.id))
    db.commit()
    db.refresh(user)
    return user


def get_or_create_profile(db: Session, user_id: int) -> UserProfile:
    profile = db.execute(select(UserProfile).where(UserProfile.user_id == user_id)).scalar_one_or_none()
    if profile:
        return profile
    profile = UserProfile(user_id=user_id)
    db.add(profile)
    db.commit()
    db.refresh(profile)
    return profile


def create_notification(db: Session, user_id: int, title: str, message: str) -> Notification:
    notification = Notification(user_id=user_id, title=title, message=message)
    db.add(notification)
    db.commit()
    db.refresh(notification)
    return notification


def create_agent_log(
    db: Session,
    *,
    user_id: int,
    agent_name: str,
    task: str,
    result: str,
    status: str = "completed",
) -> AgentLog:
    log = AgentLog(user_id=user_id, agent_name=agent_name, task=task, result=result, status=status)
    db.add(log)
    db.commit()
    db.refresh(log)
    return log


def store_agent_memory(db: Session, *, agent_name: str, memory_key: str, memory_value: Any) -> AgentMemory:
    serialized = memory_value if isinstance(memory_value, str) else json.dumps(memory_value)
    memory = AgentMemory(agent_name=agent_name, memory_key=memory_key, memory_value=serialized)
    db.add(memory)
    db.commit()
    db.refresh(memory)
    return memory


def fetch_recent_memories(db: Session, *, agent_name: str, limit: int = 10) -> list[AgentMemory]:
    stmt = (
        select(AgentMemory)
        .where(AgentMemory.agent_name == agent_name)
        .order_by(desc(AgentMemory.created_at))
        .limit(limit)
    )
    return list(db.execute(stmt).scalars())


def record_research(db: Session, *, user_id: int, topic: str, sources: str, summary: str) -> ResearchHistory:
    row = ResearchHistory(user_id=user_id, topic=topic, sources=sources, summary=summary)
    db.add(row)
    db.commit()
    db.refresh(row)
    return row


def list_research_history(db: Session, *, user_id: int, limit: int = 12) -> list[ResearchHistory]:
    stmt = (
        select(ResearchHistory)
        .where(ResearchHistory.user_id == user_id)
        .order_by(desc(ResearchHistory.created_at))
        .limit(limit)
    )
    return list(db.execute(stmt).scalars())


def record_generated_content(
    db: Session,
    *,
    user_id: int,
    content_type: str,
    topic: str,
    content: str,
) -> GeneratedContent:
    row = GeneratedContent(user_id=user_id, content_type=content_type, topic=topic, content=content)
    db.add(row)
    db.commit()
    db.refresh(row)
    return row


def list_generated_content(db: Session, *, user_id: int, limit: int = 12) -> list[GeneratedContent]:
    stmt = (
        select(GeneratedContent)
        .where(GeneratedContent.user_id == user_id)
        .order_by(desc(GeneratedContent.created_at))
        .limit(limit)
    )
    return list(db.execute(stmt).scalars())


def upsert_api_key(db: Session, *, user_id: int, service_name: str, api_key: str) -> ApiKey:
    row = db.execute(
        select(ApiKey).where(ApiKey.user_id == user_id, ApiKey.service_name == service_name)
    ).scalar_one_or_none()
    if row:
        row.api_key = api_key
    else:
        row = ApiKey(user_id=user_id, service_name=service_name, api_key=api_key)
        db.add(row)
    db.commit()
    db.refresh(row)
    return row


def record_chat(db: Session, *, user_id: int, message: str, response: str) -> ChatHistory:
    row = ChatHistory(user_id=user_id, message=message, response=response)
    db.add(row)
    db.commit()
    db.refresh(row)
    return row


def list_chat_history(db: Session, *, user_id: int, limit: int = 20) -> list[ChatHistory]:
    stmt = (
        select(ChatHistory)
        .where(ChatHistory.user_id == user_id)
        .order_by(desc(ChatHistory.created_at))
        .limit(limit)
    )
    return list(db.execute(stmt).scalars())


def create_email(db: Session, *, user_id: int, sender_email: str, subject: str, body: str) -> Email:
    row = Email(user_id=user_id, sender_email=sender_email, subject=subject, body=body)
    db.add(row)
    db.commit()
    db.refresh(row)
    return row


def list_emails(db: Session, *, user_id: int) -> list[Email]:
    stmt = select(Email).where(Email.user_id == user_id).order_by(desc(Email.received_at))
    return list(db.execute(stmt).scalars())


def get_email(db: Session, *, email_id: int, user_id: int) -> Email | None:
    stmt = select(Email).where(Email.id == email_id, Email.user_id == user_id)
    return db.execute(stmt).scalar_one_or_none()


def record_email_reply(db: Session, *, email_id: int, ai_summary: str, suggested_reply: str) -> EmailReply:
    row = EmailReply(email_id=email_id, ai_summary=ai_summary, suggested_reply=suggested_reply)
    db.add(row)
    db.commit()
    db.refresh(row)
    return row


def list_email_replies(db: Session, *, email_id: int) -> list[EmailReply]:
    stmt = select(EmailReply).where(EmailReply.email_id == email_id).order_by(desc(EmailReply.created_at))
    return list(db.execute(stmt).scalars())


def list_notifications(db: Session, *, user_id: int, limit: int = 20) -> list[Notification]:
    stmt = (
        select(Notification)
        .where(Notification.user_id == user_id)
        .order_by(desc(Notification.created_at))
        .limit(limit)
    )
    return list(db.execute(stmt).scalars())


def list_trends(db: Session, *, platform: str | None = None, limit: int = 20) -> list[SocialTrend]:
    stmt = select(SocialTrend).order_by(desc(SocialTrend.popularity_score), desc(SocialTrend.created_at)).limit(limit)
    if platform:
        stmt = (
            select(SocialTrend)
            .where(SocialTrend.platform == platform)
            .order_by(desc(SocialTrend.popularity_score), desc(SocialTrend.created_at))
            .limit(limit)
        )
    return list(db.execute(stmt).scalars())


def create_trend(
    db: Session,
    *,
    platform: str,
    topic: str,
    popularity_score: float,
    trend_source: str,
) -> SocialTrend:
    row = SocialTrend(
        platform=platform,
        topic=topic,
        popularity_score=popularity_score,
        trend_source=trend_source,
    )
    db.add(row)
    db.commit()
    db.refresh(row)
    return row


def create_embedding(db: Session, *, content_id: int, content_type: str, embedding: str) -> VectorEmbedding:
    row = VectorEmbedding(content_id=content_id, content_type=content_type, embedding=embedding)
    db.add(row)
    db.commit()
    db.refresh(row)
    return row
