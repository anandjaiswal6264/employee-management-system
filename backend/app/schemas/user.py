
from pydantic import BaseModel, EmailStr, ConfigDict


# Create User
class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str
    role_id: int
    company_id: int


# Update User
class UserUpdate(BaseModel):
    username: str | None = None
    email: EmailStr | None = None
    role_id: int | None = None
    company_id: int | None = None


# User API Response
class UserResponse(BaseModel):
    id: int
    username: str
    email: EmailStr
    role_id: int
    company_id: int

    model_config = ConfigDict(from_attributes=True)
