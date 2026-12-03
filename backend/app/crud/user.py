
from sqlalchemy.orm import Session

from app.models.user import User
from app.schemas.user import UserCreate, UserUpdate
from app.core.security import hash_password


# POST - Create User
def create_user(db: Session, user: UserCreate):
    db_user = User(
        username=user.username,
        email=user.email,
        hashed_password=hash_password(user.password),
        role_id=user.role_id,
        company_id=user.company_id
    )

    db.add(db_user)
    db.commit()
    db.refresh(db_user)

    return db_user


# GET - Get All Users
def get_users(db: Session):
    return db.query(User).all()


# GET - Get Single User
def get_user(db: Session, user_id: int):
    return db.query(User).filter(User.id == user_id).first()


# PUT - Full Update User
def replace_user(db: Session, user_id: int, user_data: UserCreate):
    db_user = get_user(db, user_id)

    if db_user is None:
        return None

    db_user.username = user_data.username
    db_user.email = user_data.email
    db_user.hashed_password = hash_password(user_data.password)
    db_user.role_id = user_data.role_id
    db_user.company_id = user_data.company_id

    db.commit()
    db.refresh(db_user)

    return db_user


# PATCH - Partial Update User
def update_user(db: Session, user_id: int, user_data: UserUpdate):
    db_user = get_user(db, user_id)

    if db_user is None:
        return None

    update_data = user_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(db_user, key, value)

    db.commit()
    db.refresh(db_user)

    return db_user


# DELETE - Delete User
def delete_user(db: Session, user_id: int):
    db_user = get_user(db, user_id)

    if db_user is None:
        return None

    db.delete(db_user)
    db.commit()

    return db_user

