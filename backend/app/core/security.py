from datetime import datetime, timedelta, timezone

import jwt
from argon2 import PasswordHasher
from argon2.exceptions import InvalidHashError, VerificationError, VerifyMismatchError

from app.core.config import get_settings

_password_hasher = PasswordHasher()
_ALGORITHM = "HS256"


def hash_password(password: str) -> str:
    return _password_hasher.hash(password)


def verify_password(password: str, password_hash: str) -> bool:
    try:
        return _password_hasher.verify(password_hash, password)
    except (InvalidHashError, VerificationError, VerifyMismatchError):
        return False


def _signing_key() -> str:
    key = get_settings().secret_key
    if len(key) < 32:
        raise ValueError("APP_SECRET_KEY must contain at least 32 characters before authentication can be used.")
    return key


def create_access_token(user_id: str, token_version: int) -> tuple[str, int]:
    settings = get_settings()
    expires_in = settings.access_token_expire_minutes * 60
    now = datetime.now(timezone.utc)
    payload = {"sub": user_id, "ver": token_version, "iat": now, "exp": now + timedelta(seconds=expires_in)}
    return jwt.encode(payload, _signing_key(), algorithm=_ALGORITHM), expires_in


def decode_access_token(token: str) -> dict:
    return jwt.decode(token, _signing_key(), algorithms=[_ALGORITHM], options={"require": ["sub", "ver", "iat", "exp"]})
