from __future__ import annotations

from sqlalchemy.orm import Session

from app.database import queries


class AdminService:
    def overview(self, db: Session) -> dict:
        return {
            "user_count": queries.user_count(db),
        }
