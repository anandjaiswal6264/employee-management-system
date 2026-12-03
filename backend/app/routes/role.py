
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.role import (
    RoleCreate,
    RoleUpdate,
    RoleResponse
)
from app.crud import role as role_crud

router = APIRouter(prefix="/roles", tags=["Roles"])


# POST - Create Role
@router.post(
    "/",
    response_model=RoleResponse,
    status_code=status.HTTP_201_CREATED
)
def create_role(role: RoleCreate, db: Session = Depends(get_db)):
    return role_crud.create_role(db, role)


# GET - Get All Roles
@router.get("/", response_model=list[RoleResponse])
def get_roles(db: Session = Depends(get_db)):
    return role_crud.get_roles(db)


# GET - Get Single Role
@router.get("/{role_id}", response_model=RoleResponse)
def get_role(role_id: int, db: Session = Depends(get_db)):
    db_role = role_crud.get_role(db, role_id)

    if db_role is None:
        raise HTTPException(status_code=404, detail="Role not found")

    return db_role


# PUT - Full Update Role
@router.put("/{role_id}", response_model=RoleResponse)
def replace_role(
    role_id: int,
    role: RoleCreate,
    db: Session = Depends(get_db)
):
    db_role = role_crud.replace_role(db, role_id, role)

    if db_role is None:
        raise HTTPException(status_code=404, detail="Role not found")

    return db_role


# PATCH - Partial Update Role
@router.patch("/{role_id}", response_model=RoleResponse)
def update_role(
    role_id: int,
    role: RoleUpdate,
    db: Session = Depends(get_db)
):
    db_role = role_crud.update_role(db, role_id, role)

    if db_role is None:
        raise HTTPException(status_code=404, detail="Role not found")

    return db_role


# DELETE - Delete Role
@router.delete("/{role_id}")
def delete_role(role_id: int, db: Session = Depends(get_db)):
    db_role = role_crud.delete_role(db, role_id)

    if db_role is None:
        raise HTTPException(status_code=404, detail="Role not found")

    return {
        "message": "Role deleted successfully",
        "role_id": role_id
    }
