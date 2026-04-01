from __future__ import annotations

from sqlalchemy.orm import Session

from app.database import crud


class ChatService:
    def respond(self, db: Session, *, user_id: int, message: str) -> dict:
        response = (
            f"Here is a practical answer to '{message}': focus on the audience outcome, "
            "keep the hook specific, and turn the same idea into research, writing, and social content."
        )
        crud.record_chat(db, user_id=user_id, message=message, response=response)
        crud.create_agent_log(
            db,
            user_id=user_id,
            agent_name="chat_agent",
            task="assistant_chat",
            result="Answered a dashboard chat prompt",
        )
        return {"message": message, "response": response}

    def history(self, db: Session, *, user_id: int) -> list[dict]:
        return [
            {
                "id": row.id,
                "message": row.message,
                "response": row.response,
                "created_at": row.created_at.isoformat(),
            }
            for row in crud.list_chat_history(db, user_id=user_id)
        ]
