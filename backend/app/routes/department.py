
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.department import (
    DepartmentCreate,
    DepartmentUpdate,
    DepartmentResponse
)
from app.crud import department as department_crud


router = APIRouter(
    prefix="/departments",
    tags=["Departments"]
)


# POST - Create Department
@router.post("/", response_model=DepartmentResponse, status_code=status.HTTP_201_CREATED)
def create_department(
    department: DepartmentCreate,
    db: Session = Depends(get_db)
):
    return department_crud.create_department(db, department)


# GET - All Departments
@router.get("/", response_model=list[DepartmentResponse])
def get_departments(db: Session = Depends(get_db)):
    return department_crud.get_departments(db)


# GET - Department by ID
@router.get("/{department_id}", response_model=DepartmentResponse)
def get_department(
    department_id: int,
    db: Session = Depends(get_db)
):
    db_department = department_crud.get_department(db, department_id)

    if db_department is None:
        raise HTTPException(status_code=404, detail="Department not found")

    return db_department


# PUT - Replace Department
@router.put("/{department_id}", response_model=DepartmentResponse)
def replace_department(
    department_id: int,
    department: DepartmentCreate,
    db: Session = Depends(get_db)
):
    db_department = department_crud.replace_department(
        db, department_id, department
    )

    if db_department is None:
        raise HTTPException(status_code=404, detail="Department not found")

    return db_department


# PATCH - Partial Update
@router.patch("/{department_id}", response_model=DepartmentResponse)
def update_department(
    department_id: int,
    department: DepartmentUpdate,
    db: Session = Depends(get_db)
):
    db_department = department_crud.update_department(
        db, department_id, department
    )

    if db_department is None:
        raise HTTPException(status_code=404, detail="Department not found")

    return db_department


# DELETE - Delete Department
@router.delete("/{department_id}")
def delete_department(
    department_id: int,
    db: Session = Depends(get_db)
):
    db_department = department_crud.delete_department(db, department_id)

    if db_department is None:
        raise HTTPException(status_code=404, detail="Department not found")

    return {
        "message": "Department deleted successfully",
        "department_id": department_id
    }
