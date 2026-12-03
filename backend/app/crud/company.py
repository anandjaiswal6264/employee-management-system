
from sqlalchemy.orm import Session

from app.models.company import Company
from app.schemas.company import CompanyCreate, CompanyUpdate


# CREATE - POST
def create_company(db: Session, company: CompanyCreate):
    db_company = Company(
        name=company.name,
        email=company.email,
        address=company.address
    )

    db.add(db_company)
    db.commit()
    db.refresh(db_company)

    return db_company


# READ ALL - GET
def get_companies(db: Session):
    return db.query(Company).all()


# READ ONE - GET
def get_company(db: Session, company_id: int):
    return db.query(Company).filter(
        Company.id == company_id
    ).first()


# UPDATE - PUT (Full Update)
def replace_company(
    db: Session,
    company_id: int,
    company_data: CompanyCreate
):
    db_company = get_company(db, company_id)

    if db_company is None:
        return None

    db_company.name = company_data.name
    db_company.email = company_data.email
    db_company.address = company_data.address

    db.commit()
    db.refresh(db_company)

    return db_company


# PARTIAL UPDATE - PATCH
def update_company(
    db: Session,
    company_id: int,
    company_data: CompanyUpdate
):
    db_company = get_company(db, company_id)

    if db_company is None:
        return None

    update_data = company_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(db_company, key, value)

    db.commit()
    db.refresh(db_company)

    return db_company


# DELETE
def delete_company(db: Session, company_id: int):
    db_company = get_company(db, company_id)

    if db_company is None:
        return None

    db.delete(db_company)
    db.commit()

    return db_company
