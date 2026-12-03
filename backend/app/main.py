from fastapi import FastAPI

from app.routes import company, department, employee, role, user, auth

app = FastAPI(
    title="Employee Management System API",
    description="FastAPI CRUD API with MySQL and JWT Authentication",
    version="1.0.0"
)

app.include_router(company.router)
app.include_router(department.router)
app.include_router(employee.router)
app.include_router(role.router)
app.include_router(user.router)
app.include_router(auth.router)


@app.get("/")
def home():
    return {"message": "Employee Management System API is running"}