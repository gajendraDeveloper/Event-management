from typing import Generator
from fastapi import Depends, status
from fastapi.security import OAuth2PasswordBearer
import jwt
from sqlalchemy.orm import Session
from app.core.config import settings
from app.core.database import SessionLocal
from app.errors.handlers import CredentialsException, AccessDeniedException
from app.models.user import User
from app.crud.user import get_user_by_id
from app.schemas.user import TokenPayload

# OAuth2 scheme token receiver
oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl=f"{settings.API_V1_STR}/auth/login"
)

def get_db() -> Generator[Session, None, None]:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def get_current_user(
    db: Session = Depends(get_db),
    token: str = Depends(oauth2_scheme)
) -> User:
    try:
        payload = jwt.decode(
            token, 
            settings.SECRET_KEY, 
            algorithms=[settings.ALGORITHM]
        )
        token_data = TokenPayload(
            sub=int(payload.get("sub")),
            role=payload.get("role"),
            name=payload.get("name"),
            type=payload.get("type")
        )
        if token_data.type != "access":
            raise CredentialsException(message="Invalid token type: Access token expected")
    except (jwt.PyJWTError, ValueError):
        raise CredentialsException()
        
    user = get_user_by_id(db, user_id=token_data.sub)
    if not user:
        raise CredentialsException(message="User account could not be located")
    return user

def get_current_active_user(
    current_user: User = Depends(get_current_user)
) -> User:
    if not current_user.is_active:
        raise AccessDeniedException(message="Inactive account: Access disabled")
    return current_user

def get_current_admin_user(
    current_user: User = Depends(get_current_active_user)
) -> User:
    if current_user.role != "admin":
        raise AccessDeniedException(message="Access Denied: Admin role required")
    return current_user
