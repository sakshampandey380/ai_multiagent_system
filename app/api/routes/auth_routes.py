from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel, EmailStr, Field
from sqlalchemy.orm import Session

from app.auth import hash_password, login_response, logout_response, verify_password
from app.database import crud
from app.dependencies import get_db


router = APIRouter(prefix="/api/auth", tags=["auth"])


class SignupPayload(BaseModel):
    name: str = Field(min_length=2, max_length=120)
    email: EmailStr
    password: str = Field(min_length=6, max_length=128)


class LoginPayload(BaseModel):
    email: EmailStr
    password: str


@router.post("/signup")
def signup(payload: SignupPayload, db: Session = Depends(get_db)):
    if crud.get_user_by_email(db, payload.email):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Email already registered")
    user = crud.create_user(
        db,
        name=payload.name,
        email=payload.email,
        password_hash=hash_password(payload.password),
    )
    crud.create_notification(db, user.id, "Welcome aboard", "Your multi-agent workspace is ready.")
    return login_response(user, {"ok": True, "redirect": "/journey"})


@router.post("/login")
def login(payload: LoginPayload, db: Session = Depends(get_db)):
    user = crud.get_user_by_email(db, payload.email)
    if not user or not verify_password(payload.password, user.password_hash):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid email or password")
    return login_response(user, {"ok": True, "redirect": "/journey"})


@router.post("/logout")
def logout():
    return logout_response({"ok": True, "redirect": "/login"})
