from __future__ import annotations

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.dependencies import get_current_user, get_db
from app.services.notification_service import NotificationService


router = APIRouter(prefix="/api/notifications", tags=["notifications"])
service = NotificationService()


@router.get("")
def list_notifications(db: Session = Depends(get_db), user=Depends(get_current_user)):
    return {"items": service.list_items(db, user_id=user.id)}


@router.post("/{notification_id}/read")
def mark_read(notification_id: int, db: Session = Depends(get_db), user=Depends(get_current_user)):
    return {"ok": service.mark_read(db, notification_id=notification_id, user_id=user.id)}
