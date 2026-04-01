from __future__ import annotations

from app.tools.embedding_generator import generate_embedding


class EmbeddingService:
    def build_embedding(self, text: str) -> str:
        return generate_embedding(text)
