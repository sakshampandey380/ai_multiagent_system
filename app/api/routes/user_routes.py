from __future__ import annotations

from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.dependencies import get_current_user, get_db
from app.services.user_service import UserService


router = APIRouter(prefix="/api/user", tags=["user"])
service = UserService()


class ProfilePayload(BaseModel):
    bio: str = ""
    language_id: int | None = None
    country_id: int | None = None
    profile_image: str | None = None


@router.get("/me")
def me(db: Session = Depends(get_db), user=Depends(get_current_user)):
    return service.me(db, user=user)


@router.get("/dashboard")
def dashboard(db: Session = Depends(get_db), user=Depends(get_current_user)):
    return service.dashboard(db, user=user)


@router.get("/reference-data")
def reference_data(db: Session = Depends(get_db), user=Depends(get_current_user)):
    return service.reference_lists(db)


@router.put("/profile")
def update_profile(payload: ProfilePayload, db: Session = Depends(get_db), user=Depends(get_current_user)):
    return service.update_profile(
        db,
        user=user,
        bio=payload.bio,
        language_id=payload.language_id,
        country_id=payload.country_id,
        profile_image=payload.profile_image,
    )
