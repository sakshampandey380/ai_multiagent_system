from __future__ import annotations

import base64
import hashlib
import hmac
import json
import os
from typing import Any

from fastapi import Request
from fastapi.responses import JSONResponse

from app.config import SECRET_KEY, SESSION_NAME


def hash_password(password: str) -> str:
    salt = os.urandom(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, 120_000)
    return f"{salt.hex()}${digest.hex()}"


def verify_password(password: str, stored_hash: str) -> bool:
    try:
        salt_hex, digest_hex = stored_hash.split("$", maxsplit=1)
    except ValueError:
        return False
    expected = bytes.fromhex(digest_hex)
    candidate = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        bytes.fromhex(salt_hex),
        120_000,
    )
    return hmac.compare_digest(candidate, expected)


def _sign_payload(payload: bytes) -> str:
    return hmac.new(SECRET_KEY.encode("utf-8"), payload, hashlib.sha256).hexdigest()


def create_session_token(user: Any) -> str:
    payload = json.dumps(
        {
            "id": user.id,
            "name": user.name,
            "email": user.email,
            "role": getattr(user, "role", "user"),
        }
    ).encode("utf-8")
    encoded = base64.urlsafe_b64encode(payload).decode("utf-8")
    return f"{encoded}.{_sign_payload(payload)}"


def get_session_user(request: Request) -> dict[str, Any] | None:
    token = request.cookies.get(SESSION_NAME)
    if not token or "." not in token:
        return None
    encoded, signature = token.split(".", maxsplit=1)
    try:
        payload = base64.urlsafe_b64decode(encoded.encode("utf-8"))
    except Exception:
        return None
    if not hmac.compare_digest(signature, _sign_payload(payload)):
        return None
    try:
        return json.loads(payload.decode("utf-8"))
    except json.JSONDecodeError:
        return None


def login_response(user: Any, body: dict[str, Any]) -> JSONResponse:
    response = JSONResponse(body)
    response.set_cookie(
        SESSION_NAME,
        create_session_token(user),
        httponly=True,
        samesite="lax",
        max_age=7 * 24 * 60 * 60,
    )
    return response


def logout_response(body: dict[str, Any]) -> JSONResponse:
    response = JSONResponse(body)
    response.delete_cookie(SESSION_NAME)
    return response
