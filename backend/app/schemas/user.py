from datetime import datetime
from typing import Optional
from pydantic import BaseModel, EmailStr, ConfigDict, Field

class UserBase(BaseModel):
    email: EmailStr
    name: str
    role: str = "attendee"  # admin, attendee

class UserCreate(UserBase):
    password: str

class UserUpdate(BaseModel):
    email: Optional[EmailStr] = None
    name: Optional[str] = None
    password: Optional[str] = None
    role: Optional[str] = None
    is_active: Optional[bool] = None

class UserResponse(UserBase):
    id: int
    is_active: bool
    created_at: datetime

    # Enable ORM integration
    model_config = ConfigDict(from_attributes=True)


# Authentication Schema Outputs
class Token(BaseModel):
    access_token: str = Field(..., serialization_alias="accessToken", validation_alias="accessToken")
    refresh_token: str = Field(..., serialization_alias="refreshToken", validation_alias="refreshToken")
    token_type: str = Field("bearer", serialization_alias="tokenType", validation_alias="tokenType")
    
    model_config = ConfigDict(populate_by_name=True)

class TokenRefreshRequest(BaseModel):
    refresh_token: str = Field(..., serialization_alias="refreshToken", validation_alias="refreshToken")
    
    model_config = ConfigDict(populate_by_name=True)

class TokenPayload(BaseModel):
    sub: Optional[int] = None
    role: Optional[str] = None
    name: Optional[str] = None
    type: Optional[str] = None
