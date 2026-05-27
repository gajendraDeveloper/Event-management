from datetime import timedelta
from fastapi import APIRouter, Depends, status
from fastapi.security import OAuth2PasswordRequestForm
import jwt
from sqlalchemy.orm import Session
from app.api import deps
from app.core import security
from app.core.config import settings
from app.crud import user as crud_user
from app.schemas.user import UserCreate, UserResponse, Token, TokenRefreshRequest
from app.errors.handlers import EventSphereException, CredentialsException

router = APIRouter()

@router.post("/login", response_model=Token)
def login_access_token(
    db: Session = Depends(deps.get_db),
    form_data: OAuth2PasswordRequestForm = Depends()
) -> Token:
    # Standard OAuth2 form fields: username maps to email, password to password
    user = crud_user.authenticate_user(
        db, email=form_data.username, password=form_data.password
    )
    if not user:
        raise CredentialsException(message="Incorrect email address or password")
        
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = security.create_access_token(
        subject=user.id,
        role=user.role,
        name=user.name,
        expires_delta=access_token_expires
    )
    refresh_token = security.create_refresh_token(
        subject=user.id,
        role=user.role,
        name=user.name
    )
    return Token(access_token=access_token, refresh_token=refresh_token)

@router.post("/refresh", response_model=Token)
def refresh_access_token(
    *,
    db: Session = Depends(deps.get_db),
    body: TokenRefreshRequest
) -> Token:
    try:
        payload = jwt.decode(
            body.refresh_token,
            settings.SECRET_KEY,
            algorithms=[settings.ALGORITHM]
        )
        token_type = payload.get("type")
        if token_type != "refresh":
            raise CredentialsException(message="Invalid token type: Refresh token expected")
            
        user_id = int(payload.get("sub"))
    except (jwt.PyJWTError, ValueError, KeyError):
        raise CredentialsException(message="Invalid or expired refresh token")
        
    user = crud_user.get_user_by_id(db, user_id=user_id)
    if not user or not user.is_active:
        raise CredentialsException(message="User account is inactive or not found")
        
    # Generate new access token and a rotated new refresh token for security rotation strategy
    new_access_token = security.create_access_token(
        subject=user.id,
        role=user.role,
        name=user.name
    )
    new_refresh_token = security.create_refresh_token(
        subject=user.id,
        role=user.role,
        name=user.name
    )
    return Token(access_token=new_access_token, refresh_token=new_refresh_token)

@router.post("/register", response_model=UserResponse)
def register_user(
    *,
    db: Session = Depends(deps.get_db),
    user_in: UserCreate
) -> UserResponse:
    user = crud_user.get_user_by_email(db, email=user_in.email)
    if user:
        raise EventSphereException(
            message="A user with this email address already exists in the system."
        )
    user = crud_user.create_user(db, user_in=user_in)
    return user

@router.get("/me", response_model=UserResponse)
def read_user_me(
    current_user = Depends(deps.get_current_active_user)
) -> UserResponse:
    return current_user
