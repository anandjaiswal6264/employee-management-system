
from pydantic import BaseModel, ConfigDict


# Create Role
class RoleCreate(BaseModel):
    name: str
    description: str | None = None


# Update Role
class RoleUpdate(BaseModel):
    name: str | None = None
    description: str | None = None


# Role API Response
class RoleResponse(BaseModel):
    id: int
    name: str
    description: str | None = None

    model_config = ConfigDict(from_attributes=True)
