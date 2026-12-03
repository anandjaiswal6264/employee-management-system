
from sqlalchemy.orm import Session

from app.models.employee import Employee
from app.schemas.employee import EmployeeCreate, EmployeeUpdate


# POST - Create Employee
def create_employee(db: Session, employee: EmployeeCreate):
    db_employee = Employee(
        name=employee.name,
        email=employee.email,
        phone=employee.phone,
        salary=employee.salary,
        department_id=employee.department_id,
        company_id=employee.company_id
    )

    db.add(db_employee)
    db.commit()
    db.refresh(db_employee)

    return db_employee


# GET - Get All Employees
def get_employees(db: Session):
    return db.query(Employee).all()


# GET - Get Single Employee
def get_employee(db: Session, employee_id: int):
    return db.query(Employee).filter(
        Employee.id == employee_id
    ).first()


# PUT - Replace Employee
def replace_employee(
    db: Session,
    employee_id: int,
    employee_data: EmployeeCreate
):
    db_employee = get_employee(db, employee_id)

    if db_employee is None:
        return None

    db_employee.name = employee_data.name
    db_employee.email = employee_data.email
    db_employee.phone = employee_data.phone
    db_employee.salary = employee_data.salary
    db_employee.department_id = employee_data.department_id
    db_employee.company_id = employee_data.company_id

    db.commit()
    db.refresh(db_employee)

    return db_employee


# PATCH - Partial Update Employee
def update_employee(
    db: Session,
    employee_id: int,
    employee_data: EmployeeUpdate
):
    db_employee = get_employee(db, employee_id)

    if db_employee is None:
        return None

    update_data = employee_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(db_employee, key, value)

    db.commit()
    db.refresh(db_employee)

    return db_employee


# DELETE - Delete Employee
def delete_employee(db: Session, employee_id: int):
    db_employee = get_employee(db, employee_id)

    if db_employee is None:
        return None

    db.delete(db_employee)
    db.commit()

    return db_employee
