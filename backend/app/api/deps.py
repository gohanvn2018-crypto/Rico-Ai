from typing import Annotated

from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session

from app.core.security import decode_access_token
from app.db.models import User, WorkspaceMember
from app.db.session import get_db

_bearer = HTTPBearer(auto_error=False)


def get_current_user(credentials: Annotated[HTTPAuthorizationCredentials | None, Depends(_bearer)], db: Annotated[Session, Depends(get_db)]) -> User:
    unauthorized = HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid or expired authentication credentials.", headers={"WWW-Authenticate": "Bearer"})
    if credentials is None:
        raise unauthorized
    try:
        claims = decode_access_token(credentials.credentials)
        user_id, token_version = claims.get("sub"), claims.get("ver")
        if not isinstance(user_id, str) or not isinstance(token_version, int):
            raise unauthorized
    except Exception:
        raise unauthorized
    user = db.get(User, user_id)
    if user is None or not user.is_active or user.token_version != token_version:
        raise unauthorized
    return user


def get_workspace_member(db: Session, workspace_id: str, user_id: str) -> WorkspaceMember:
    membership = db.query(WorkspaceMember).filter_by(workspace_id=workspace_id, user_id=user_id).first()
    if membership is None:
        raise HTTPException(status_code=404, detail="Workspace not found.")
    return membership
