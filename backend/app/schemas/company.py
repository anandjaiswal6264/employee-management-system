
from pydantic import BaseModel, EmailStr, ConfigDict


# Data received from API
class CompanyCreate(BaseModel):
    name: str
    email: EmailStr
    address: str | None = None


# Data used when updating company
class CompanyUpdate(BaseModel):
    name: str | None = None
    email: EmailStr | None = None
    address: str | None = None


# Data returned by API
class CompanyResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    address: str | None = None

    model_config = ConfigDict(from_attributes=True)
