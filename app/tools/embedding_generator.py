from __future__ import annotations

import hashlib
import json


def generate_embedding(text: str, dimensions: int = 12) -> str:
    digest = hashlib.sha256(text.encode("utf-8")).digest()
    values = [round(byte / 255, 6) for byte in digest[:dimensions]]
    return json.dumps(values)
