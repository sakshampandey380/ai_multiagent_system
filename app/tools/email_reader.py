from __future__ import annotations

from app.tools.web_scraper import normalize_text


def summarize_email_body(body: str) -> str:
    clean = normalize_text(body)
    if len(clean) <= 180:
        return clean
    return clean[:177] + "..."
