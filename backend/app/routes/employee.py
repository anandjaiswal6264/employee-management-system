
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.employee import (
    EmployeeCreate,
    EmployeeUpdate,
    EmployeeResponse
)
from app.crud import employee as employee_crud

router = APIRouter(
    prefix="/employees",
    tags=["Employees"]
)


# POST - Create Employee
@router.post("/", response_model=EmployeeResponse, status_code=status.HTTP_201_CREATED)
def create_employee(
    employee: EmployeeCreate,
    db: Session = Depends(get_db)
):
    return employee_crud.create_employee(db, employee)


# GET - Get All Employees
@router.get("/", response_model=list[EmployeeResponse])
def get_employees(db: Session = Depends(get_db)):
    return employee_crud.get_employees(db)


# GET - Get Single Employee
@router.get("/{employee_id}", response_model=EmployeeResponse)
def get_employee(employee_id: int, db: Session = Depends(get_db)):
    db_employee = employee_crud.get_employee(db, employee_id)

    if db_employee is None:
        raise HTTPException(status_code=404, detail="Employee not found")

    return db_employee


# PUT - Full Update
@router.put("/{employee_id}", response_model=EmployeeResponse)
def replace_employee(
    employee_id: int,
    employee: EmployeeCreate,
    db: Session = Depends(get_db)
):
    db_employee = employee_crud.replace_employee(db, employee_id, employee)

    if db_employee is None:
        raise HTTPException(status_code=404, detail="Employee not found")

    return db_employee


# PATCH - Partial Update
@router.patch("/{employee_id}", response_model=EmployeeResponse)
def update_employee(
    employee_id: int,
    employee: EmployeeUpdate,
    db: Session = Depends(get_db)
):
    db_employee = employee_crud.update_employee(db, employee_id, employee)

    if db_employee is None:
        raise HTTPException(status_code=404, detail="Employee not found")

    return db_employee


# DELETE - Delete Employee
@router.delete("/{employee_id}")
def delete_employee(employee_id: int, db: Session = Depends(get_db)):
    db_employee = employee_crud.delete_employee(db, employee_id)

    if db_employee is None:
        raise HTTPException(status_code=404, detail="Employee not found")

    return {
        "message": "Employee deleted successfully",
        "employee_id": employee_id
    }
