from __future__ import annotations

from sqlalchemy.orm import Session

from app.database import crud


class NotificationService:
    def list_items(self, db: Session, *, user_id: int) -> list[dict]:
        return [
            {
                "id": row.id,
                "title": row.title,
                "message": row.message,
                "is_read": row.is_read,
                "created_at": row.created_at.isoformat(),
            }
            for row in crud.list_notifications(db, user_id=user_id)
        ]

    def mark_read(self, db: Session, *, notification_id: int, user_id: int) -> bool:
        rows = crud.list_notifications(db, user_id=user_id, limit=100)
        for row in rows:
            if row.id == notification_id:
                row.is_read = True
                db.commit()
                return True
        return False
