from __future__ import annotations

from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.dependencies import get_current_user, get_db
from app.services.chat_service import ChatService


router = APIRouter(prefix="/api/chat", tags=["chat"])
service = ChatService()


class ChatPayload(BaseModel):
    message: str


@router.post("")
def chat(payload: ChatPayload, db: Session = Depends(get_db), user=Depends(get_current_user)):
    return service.respond(db, user_id=user.id, message=payload.message)


@router.get("/history")
def history(db: Session = Depends(get_db), user=Depends(get_current_user)):
    return {"items": service.history(db, user_id=user.id)}
