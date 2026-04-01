from __future__ import annotations

import re


def normalize_text(value: str) -> str:
    text = re.sub(r"\s+", " ", value or "").strip()
    return text
