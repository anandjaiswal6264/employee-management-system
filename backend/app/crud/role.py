
from sqlalchemy.orm import Session

from app.models.role import Role
from app.schemas.role import RoleCreate, RoleUpdate


# POST - Create Role
def create_role(db: Session, role: RoleCreate):
    db_role = Role(
        name=role.name,
        description=role.description
    )

    db.add(db_role)
    db.commit()
    db.refresh(db_role)

    return db_role


# GET - Get All Roles
def get_roles(db: Session):
    return db.query(Role).all()


# GET - Get Single Role
def get_role(db: Session, role_id: int):
    return db.query(Role).filter(Role.id == role_id).first()


# PUT - Full Update Role
def replace_role(db: Session, role_id: int, role_data: RoleCreate):
    db_role = get_role(db, role_id)

    if db_role is None:
        return None

    db_role.name = role_data.name
    db_role.description = role_data.description

    db.commit()
    db.refresh(db_role)

    return db_role


# PATCH - Partial Update Role
def update_role(db: Session, role_id: int, role_data: RoleUpdate):
    db_role = get_role(db, role_id)

    if db_role is None:
        return None

    update_data = role_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(db_role, key, value)

    db.commit()
    db.refresh(db_role)

    return db_role


# DELETE - Delete Role
def delete_role(db: Session, role_id: int):
    db_role = get_role(db, role_id)

    if db_role is None:
        return None

    db.delete(db_role)
    db.commit()

    return db_role
