from __future__ import annotations

from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.dependencies import get_current_user, get_db
from app.services.social_service import SocialService


router = APIRouter(prefix="/api/social", tags=["social"])
service = SocialService()


class SocialPayload(BaseModel):
    niche: str = ""
    platforms: list[str] = []
    social_links: dict[str, str] = {}
    goal: str = ""


@router.post("/analyze")
def analyze(payload: SocialPayload, db: Session = Depends(get_db), user=Depends(get_current_user)):
    return service.analyze(
        db,
        user_id=user.id,
        niche=payload.niche,
        platforms=payload.platforms,
        social_links=payload.social_links,
        goal=payload.goal,
    )


@router.get("/trends")
def trends(db: Session = Depends(get_db), user=Depends(get_current_user)):
    return {"items": service.trends(db)}
