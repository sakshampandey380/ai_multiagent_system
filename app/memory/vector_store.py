from __future__ import annotations

from sqlalchemy.orm import Session

from app.database.crud import create_embedding


class VectorStore:
    def save(self, db: Session, *, content_id: int, content_type: str, embedding: str) -> None:
        create_embedding(db, content_id=content_id, content_type=content_type, embedding=embedding)
