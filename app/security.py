from datetime import datetime, timedelta, timezone
from typing import Any

import jwt

from .config import settings


def create_access_token(user_id: str, nickname: str) -> str:
    now = datetime.now(timezone.utc)
    payload = {
        "sub": user_id,
        "nickname": nickname,
        "iat": now,
        "exp": now + timedelta(minutes=settings.jwt_exp_minutes),
    }
    return jwt.encode(payload, settings.jwt_secret, algorithm=settings.jwt_algorithm)


def verify_access_token(token: str) -> dict[str, Any] | None:
    try:
        decoded = jwt.decode(
            token,
            settings.jwt_secret,
            algorithms=[settings.jwt_algorithm],
        )
    except jwt.ExpiredSignatureError:
        return None
    except jwt.InvalidTokenError:
        return None

    if not isinstance(decoded, dict):
        return None

    return decoded


def decode_token_strict(token: str) -> dict[str, Any]:
    """Decode token and raise PyJWT exceptions on failure.

    Use this when you want to distinguish expired vs invalid tokens.
    """
    return jwt.decode(token, settings.jwt_secret, algorithms=[settings.jwt_algorithm])