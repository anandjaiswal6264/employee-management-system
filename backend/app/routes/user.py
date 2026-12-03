
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.user import UserCreate, UserUpdate, UserResponse
from app.crud import user as user_crud

router = APIRouter(prefix="/users", tags=["Users"])


# POST - Create User
@router.post(
    "/",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED
)
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    return user_crud.create_user(db, user)


# GET - Get All Users
@router.get("/", response_model=list[UserResponse])
def get_users(db: Session = Depends(get_db)):
    return user_crud.get_users(db)


# GET - Get Single User
@router.get("/{user_id}", response_model=UserResponse)
def get_user(user_id: int, db: Session = Depends(get_db)):
    db_user = user_crud.get_user(db, user_id)

    if db_user is None:
        raise HTTPException(status_code=404, detail="User not found")

    return db_user


# PUT - Full Update User
@router.put("/{user_id}", response_model=UserResponse)
def replace_user(
    user_id: int,
    user: UserCreate,
    db: Session = Depends(get_db)
):
    db_user = user_crud.replace_user(db, user_id, user)

    if db_user is None:
        raise HTTPException(status_code=404, detail="User not found")

    return db_user


# PATCH - Partial Update User
@router.patch("/{user_id}", response_model=UserResponse)
def update_user(
    user_id: int,
    user: UserUpdate,
    db: Session = Depends(get_db)
):
    db_user = user_crud.update_user(db, user_id, user)

    if db_user is None:
        raise HTTPException(status_code=404, detail="User not found")

    return db_user


# DELETE - Delete User
@router.delete("/{user_id}")
def delete_user(user_id: int, db: Session = Depends(get_db)):
    db_user = user_crud.delete_user(db, user_id)

    if db_user is None:
        raise HTTPException(status_code=404, detail="User not found")

    return {
        "message": "User deleted successfully",
        "user_id": user_id
    }
