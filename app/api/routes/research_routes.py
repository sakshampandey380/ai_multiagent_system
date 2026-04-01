from __future__ import annotations

from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.dependencies import get_current_user, get_db
from app.services.research_service import ResearchService


router = APIRouter(prefix="/api/research", tags=["research"])
service = ResearchService()


class ResearchPayload(BaseModel):
    topic: str


@router.post("/analyze")
def analyze(payload: ResearchPayload, db: Session = Depends(get_db), user=Depends(get_current_user)):
    return service.run(db, user_id=user.id, topic=payload.topic, mode="manual")


@router.post("/auto")
def auto(payload: ResearchPayload, db: Session = Depends(get_db), user=Depends(get_current_user)):
    return service.auto_discover(db, user_id=user.id, niche=payload.topic)


@router.get("/history")
def history(db: Session = Depends(get_db), user=Depends(get_current_user)):
    return {"items": service.history(db, user_id=user.id)}
