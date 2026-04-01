from __future__ import annotations

import json
from typing import Any

import httpx

from app.config import LLM_API_KEY, LLM_API_URL, LLM_MODEL


class LLMService:
    def __init__(self) -> None:
        self.api_key = LLM_API_KEY
        self.api_url = LLM_API_URL
        self.model = LLM_MODEL

    @property
    def is_configured(self) -> bool:
        return bool(self.api_key and self.api_url)

    async def generate_text(self, *, system_prompt: str, user_prompt: str, fallback: str) -> str:
        if not self.is_configured:
            return fallback
        payload: dict[str, Any] = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
        }
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }
        try:
            async with httpx.AsyncClient(timeout=20.0) as client:
                response = await client.post(self.api_url, headers=headers, json=payload)
                response.raise_for_status()
                data = response.json()
        except Exception:
            return fallback
        choices = data.get("choices") or []
        if not choices:
            return fallback
        return (
            choices[0]
            .get("message", {})
            .get("content", fallback)
        )

    async def generate_json(self, *, system_prompt: str, user_prompt: str, fallback: dict[str, Any]) -> dict[str, Any]:
        text = await self.generate_text(
            system_prompt=system_prompt,
            user_prompt=user_prompt,
            fallback=json.dumps(fallback),
        )
        try:
            return json.loads(text)
        except Exception:
            return fallback
