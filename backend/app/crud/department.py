
from sqlalchemy.orm import Session

from app.models.department import Department
from app.schemas.department import DepartmentCreate, DepartmentUpdate


# POST - Create Department
def create_department(db: Session, department: DepartmentCreate):
    db_department = Department(
        name=department.name,
        description=department.description,
        company_id=department.company_id
    )

    db.add(db_department)
    db.commit()
    db.refresh(db_department)

    return db_department


# GET - Get All Departments
def get_departments(db: Session):
    return db.query(Department).all()


# GET - Get Department by ID
def get_department(db: Session, department_id: int):
    return db.query(Department).filter(
        Department.id == department_id
    ).first()


# PUT - Replace Department
def replace_department(
    db: Session,
    department_id: int,
    department_data: DepartmentCreate
):
    db_department = get_department(db, department_id)

    if db_department is None:
        return None

    db_department.name = department_data.name
    db_department.description = department_data.description
    db_department.company_id = department_data.company_id

    db.commit()
    db.refresh(db_department)

    return db_department


# PATCH - Partially Update Department
def update_department(
    db: Session,
    department_id: int,
    department_data: DepartmentUpdate
):
    db_department = get_department(db, department_id)

    if db_department is None:
        return None

    update_data = department_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(db_department, key, value)

    db.commit()
    db.refresh(db_department)

    return db_department


# DELETE - Delete Department
def delete_department(db: Session, department_id: int):
    db_department = get_department(db, department_id)

    if db_department is None:
        return None

    db.delete(db_department)
    db.commit()

    return db_department
