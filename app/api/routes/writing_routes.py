from __future__ import annotations

from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.dependencies import get_current_user, get_db
from app.services.content_service import ContentService


router = APIRouter(prefix="/api/writing", tags=["writing"])
service = ContentService()


class WritingPayload(BaseModel):
    topic: str
    content_type: str = "blog"
    tone: str = "confident"
    include_bullets: bool = True


@router.post("/generate")
def generate(payload: WritingPayload, db: Session = Depends(get_db), user=Depends(get_current_user)):
    return service.generate(
        db,
        user_id=user.id,
        topic=payload.topic,
        content_type=payload.content_type,
        tone=payload.tone,
        include_bullets=payload.include_bullets,
    )


@router.get("/history")
def history(db: Session = Depends(get_db), user=Depends(get_current_user)):
    return {"items": service.history(db, user_id=user.id)}
