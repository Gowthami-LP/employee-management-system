from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.database.connection import get_db
from app.models import Department
from app.schemas import DepartmentCreate, DepartmentOut

router = APIRouter(prefix="/departments", tags=["Departments"])

@router.post("", response_model=DepartmentOut, status_code=201)
def create_department(payload: DepartmentCreate, db: Session = Depends(get_db)):
    if db.scalar(select(Department).where(Department.name == payload.name)):
        raise HTTPException(409, "Department already exists")
    item = Department(**payload.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item

@router.get("", response_model=list[DepartmentOut])
def list_departments(db: Session = Depends(get_db)):
    return db.scalars(select(Department).order_by(Department.name)).all()

@router.get("/{department_id}", response_model=DepartmentOut)
def get_department(department_id: int, db: Session = Depends(get_db)):
    item = db.get(Department, department_id)
    if not item:
        raise HTTPException(404, "Department not found")
    return item

@router.put("/{department_id}", response_model=DepartmentOut)
def update_department(department_id: int, payload: DepartmentCreate, db: Session = Depends(get_db)):
    item = db.get(Department, department_id)
    if not item:
        raise HTTPException(404, "Department not found")
    item.name = payload.name
    item.location = payload.location
    db.commit()
    db.refresh(item)
    return item

@router.delete("/{department_id}", status_code=204)
def delete_department(department_id: int, db: Session = Depends(get_db)):
    item = db.get(Department, department_id)
    if not item:
        raise HTTPException(404, "Department not found")
    db.delete(item)
    db.commit()
