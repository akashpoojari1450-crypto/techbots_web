
from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr, Field


# User registration
class UserCreate(BaseModel):
    full_name: str = Field(min_length=2, max_length=150)
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)


# User login
class UserLogin(BaseModel):
    email: EmailStr
    password: str = Field(min_length=1, max_length=128)


# User update
class UserUpdate(BaseModel):
    full_name: str | None = Field(
        default=None,
        min_length=2,
        max_length=150
    )
    email: EmailStr | None = None


# User response
class UserResponse(BaseModel):
    id: int
    full_name: str
    email: EmailStr
    role_id: int
    is_active: bool
    is_approved: bool
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)

# Login token response
class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
