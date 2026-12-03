
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.company import (
    CompanyCreate,
    CompanyUpdate,
    CompanyResponse
)
from app.crud import company as company_crud


router = APIRouter(
    prefix="/companies",
    tags=["Companies"]
)


# POST - Create Company
@router.post(
    "/",
    response_model=CompanyResponse,
    status_code=status.HTTP_201_CREATED
)
def create_company(
    company: CompanyCreate,
    db: Session = Depends(get_db)
):
    return company_crud.create_company(db, company)


# GET - All Companies
@router.get("/", response_model=list[CompanyResponse])
def get_companies(db: Session = Depends(get_db)):
    return company_crud.get_companies(db)


# GET - Company by ID
@router.get("/{company_id}", response_model=CompanyResponse)
def get_company(
    company_id: int,
    db: Session = Depends(get_db)
):
    db_company = company_crud.get_company(db, company_id)

    if db_company is None:
        raise HTTPException(
            status_code=404,
            detail="Company not found"
        )

    return db_company


# PUT - Full Update
@router.put("/{company_id}", response_model=CompanyResponse)
def replace_company(
    company_id: int,
    company: CompanyCreate,
    db: Session = Depends(get_db)
):
    db_company = company_crud.replace_company(
        db, company_id, company
    )

    if db_company is None:
        raise HTTPException(
            status_code=404,
            detail="Company not found"
        )

    return db_company


# PATCH - Partial Update
@router.patch("/{company_id}", response_model=CompanyResponse)
def update_company(
    company_id: int,
    company: CompanyUpdate,
    db: Session = Depends(get_db)
):
    db_company = company_crud.update_company(
        db, company_id, company
    )

    if db_company is None:
        raise HTTPException(
            status_code=404,
            detail="Company not found"
        )

    return db_company


# DELETE - Delete Company
@router.delete("/{company_id}")
def delete_company(
    company_id: int,
    db: Session = Depends(get_db)
):
    db_company = company_crud.delete_company(db, company_id)

    if db_company is None:
        raise HTTPException(
            status_code=404,
            detail="Company not found"
        )

    return {
        "message": "Company deleted successfully",
        "company_id": company_id
    }
