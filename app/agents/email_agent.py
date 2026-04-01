from __future__ import annotations

import json

from sqlalchemy.orm import Session

from app.database import crud
from app.tools.email_reader import summarize_email_body


class EmailAgent:
    def summarize(self, db: Session, *, user_id: int, email_id: int) -> dict:
        email = crud.get_email(db, email_id=email_id, user_id=user_id)
        if not email:
            raise ValueError("Email not found")
        summary = summarize_email_body(email.body)
        replies = [
            {
                "label": "Warm professional",
                "body": f"Hi,\n\nThank you for your email about '{email.subject}'. I appreciate the context and will move forward with the next step shortly.\n\nBest regards,",
            },
            {
                "label": "Concise direct",
                "body": f"Hi,\n\nThanks for the note. I reviewed '{email.subject}' and I'm aligned with the direction. I'll reply with the next update soon.\n\nRegards,",
            },
            {
                "label": "Strategic detailed",
                "body": f"Hi,\n\nThanks for reaching out. I reviewed the details around '{email.subject}' and the main priorities are clear. My next step is to organize the action items and respond with a focused plan.\n\nBest,",
            },
            {
                "label": "Friendly collaborative",
                "body": f"Hi,\n\nAppreciate you sending this over. I've gone through the message and the intent is clear. Happy to continue the conversation and shape the best next move together.\n\nCheers,",
            },
        ]
        payload = {
            "summary": summary,
            "urgency": "High" if "urgent" in email.body.lower() else "Normal",
            "replies": replies,
        }
        crud.record_email_reply(
            db,
            email_id=email.id,
            ai_summary=summary,
            suggested_reply=json.dumps(replies),
        )
        crud.create_agent_log(
            db,
            user_id=user_id,
            agent_name="email_agent",
            task="email_summary_and_replies",
            result=f"Generated reply pack for email {email.id}",
        )
        crud.create_notification(
            db,
            user_id,
            "Email response options ready",
            f"Four polished reply options are ready for '{email.subject}'.",
        )
        return {
            "email_id": email.id,
            "subject": email.subject,
            "sender_email": email.sender_email,
            **payload,
        }
