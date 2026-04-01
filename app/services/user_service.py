from __future__ import annotations

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import crud, queries
from app.database.models import Country, Language


class UserService:
    def me(self, db: Session, *, user) -> dict:
        profile = crud.get_or_create_profile(db, user.id)
        language = db.get(Language, profile.language_id) if profile.language_id else None
        country = db.get(Country, profile.country_id) if profile.country_id else None
        return {
            "id": user.id,
            "name": user.name,
            "email": user.email,
            "role": user.role,
            "bio": profile.bio or "",
            "profile_image": profile.profile_image or "",
            "language": language.language_name if language else "",
            "country": country.country_name if country else "",
        }

    def update_profile(
        self,
        db: Session,
        *,
        user,
        bio: str,
        language_id: int | None,
        country_id: int | None,
        profile_image: str | None,
    ) -> dict:
        profile = crud.get_or_create_profile(db, user.id)
        profile.bio = bio
        profile.language_id = language_id
        profile.country_id = country_id
        profile.profile_image = profile_image
        db.commit()
        return self.me(db, user=user)

    def reference_lists(self, db: Session) -> dict:
        languages = db.execute(select(Language).order_by(Language.language_name)).scalars().all()
        countries = db.execute(select(Country).order_by(Country.country_name)).scalars().all()
        return {
            "languages": [{"id": item.id, "name": item.language_name} for item in languages],
            "countries": [{"id": item.id, "name": item.country_name} for item in countries],
        }

    def dashboard(self, db: Session, *, user) -> dict:
        counts = queries.dashboard_counts(db, user.id)
        logs = queries.recent_agent_logs(db, user.id)
        return {
            "user": self.me(db, user=user),
            "stats": counts,
            "recent_logs": [
                {
                    "agent_name": row.agent_name,
                    "task": row.task,
                    "result": row.result,
                    "status": row.status,
                    "created_at": row.created_at.isoformat(),
                }
                for row in logs
            ],
            "recent_research": [
                {
                    "topic": row.topic,
                    "summary": row.summary,
                    "created_at": row.created_at.isoformat(),
                }
                for row in crud.list_research_history(db, user_id=user.id, limit=4)
            ],
            "recent_content": [
                {
                    "topic": row.topic,
                    "content_type": row.content_type,
                    "created_at": row.created_at.isoformat(),
                }
                for row in crud.list_generated_content(db, user_id=user.id, limit=4)
            ],
            "emails": [
                {
                    "id": row.id,
                    "sender_email": row.sender_email,
                    "subject": row.subject,
                    "received_at": row.received_at.isoformat(),
                }
                for row in crud.list_emails(db, user_id=user.id)[:4]
            ],
        }
