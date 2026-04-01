from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, EmailStr
from sqlalchemy.orm import Session

from app.agents.email_agent import EmailAgent
from app.database import crud
from app.dependencies import get_current_user, get_db


router = APIRouter(prefix="/api/email", tags=["email"])
agent = EmailAgent()


class EmailPayload(BaseModel):
    sender_email: EmailStr
    subject: str
    body: str


@router.post("/import")
def import_email(payload: EmailPayload, db: Session = Depends(get_db), user=Depends(get_current_user)):
    email = crud.create_email(
        db,
        user_id=user.id,
        sender_email=payload.sender_email,
        subject=payload.subject,
        body=payload.body,
    )
    return {"ok": True, "email_id": email.id}


@router.get("/list")
def list_items(db: Session = Depends(get_db), user=Depends(get_current_user)):
    items = crud.list_emails(db, user_id=user.id)
    payload = []
    for item in items:
        payload.append(
            {
                "id": item.id,
                "sender_email": item.sender_email,
                "subject": item.subject,
                "body": item.body,
                "received_at": item.received_at.isoformat(),
            }
        )
    return {"items": payload}


@router.post("/{email_id}/summarize")
def summarize(email_id: int, db: Session = Depends(get_db), user=Depends(get_current_user)):
    try:
        return agent.summarize(db, user_id=user.id, email_id=email_id)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
