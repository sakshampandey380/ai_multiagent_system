from __future__ import annotations


def render_reply(subject: str, body: str) -> str:
    return f"Subject: Re: {subject}\n\n{body}"
