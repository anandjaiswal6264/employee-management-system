
from pydantic import BaseModel, EmailStr, ConfigDict


# Create Employee
class EmployeeCreate(BaseModel):
    name: str
    email: EmailStr
    phone: str | None = None
    salary: int
    department_id: int
    company_id: int


# Update Employee
class EmployeeUpdate(BaseModel):
    name: str | None = None
    email: EmailStr | None = None
    phone: str | None = None
    salary: int | None = None
    department_id: int | None = None
    company_id: int | None = None


# Employee API Response
class EmployeeResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    phone: str | None = None
    salary: int
    department_id: int
    company_id: int

    model_config = ConfigDict(from_attributes=True)
