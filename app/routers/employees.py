from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.database.connection import get_db
from app.models import Employee
from app.schemas import EmployeeCreate, EmployeeOut, EmployeeUpdate

router = APIRouter(prefix="/employees", tags=["Employees"])

@router.post("", response_model=EmployeeOut, status_code=201)
def create_employee(payload: EmployeeCreate, db: Session = Depends(get_db)):
    if db.scalar(select(Employee).where(Employee.email == payload.email)):
        raise HTTPException(409, "Email already exists")
    employee = Employee(**payload.model_dump())
    db.add(employee)
    db.commit()
    db.refresh(employee)
    return employee

@router.get("", response_model=list[EmployeeOut])
def list_employees(
    department_id: int | None = None,
    active: bool | None = None,
    min_salary: float | None = Query(default=None, ge=0),
    search: str | None = None,
    limit: int = Query(default=100, ge=1, le=500),
    offset: int = Query(default=0, ge=0),
    db: Session = Depends(get_db),
):
    stmt = select(Employee)
    if department_id is not None:
        stmt = stmt.where(Employee.department_id == department_id)
    if active is not None:
        stmt = stmt.where(Employee.is_active == active)
    if min_salary is not None:
        stmt = stmt.where(Employee.salary >= min_salary)
    if search:
        stmt = stmt.where(Employee.name.ilike(f"%{search}%"))
    return db.scalars(stmt.order_by(Employee.id).offset(offset).limit(limit)).all()

@router.get("/{employee_id}", response_model=EmployeeOut)
def get_employee(employee_id: int, db: Session = Depends(get_db)):
    employee = db.get(Employee, employee_id)
    if not employee:
        raise HTTPException(404, "Employee not found")
    return employee

@router.put("/{employee_id}", response_model=EmployeeOut)
def update_employee(employee_id: int, payload: EmployeeUpdate, db: Session = Depends(get_db)):
    employee = db.get(Employee, employee_id)
    if not employee:
        raise HTTPException(404, "Employee not found")
    changes = payload.model_dump(exclude_unset=True)
    if changes.get("email") and changes["email"] != employee.email:
        if db.scalar(select(Employee).where(Employee.email == changes["email"])):
            raise HTTPException(409, "Email already exists")
    for key, value in changes.items():
        setattr(employee, key, value)
    db.commit()
    db.refresh(employee)
    return employee

@router.delete("/{employee_id}", status_code=204)
def delete_employee(employee_id: int, db: Session = Depends(get_db)):
    employee = db.get(Employee, employee_id)
    if not employee:
        raise HTTPException(404, "Employee not found")
    db.delete(employee)
    db.commit()
