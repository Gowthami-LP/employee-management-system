from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import select, func, case, exists
from sqlalchemy.orm import Session
from app.database.connection import get_db
from app.models import Employee, Salary, Attendance, LeaveRequest, Department
from app.schemas import SalaryCreate, SalaryOut, AttendanceCreate, AttendanceOut, LeaveCreate, LeaveOut

router = APIRouter(tags=["Business modules"])

@router.post("/salaries", response_model=SalaryOut, status_code=201)
def create_salary(payload: SalaryCreate, db: Session = Depends(get_db)):
    if not db.get(Employee, payload.employee_id):
        raise HTTPException(404, "Employee not found")
    item = Salary(**payload.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item

@router.get("/salaries/{employee_id}", response_model=list[SalaryOut])
def salary_history(employee_id: int, db: Session = Depends(get_db)):
    return db.scalars(select(Salary).where(Salary.employee_id == employee_id).order_by(Salary.effective_date.desc())).all()

@router.post("/attendance", response_model=AttendanceOut, status_code=201)
def create_attendance(payload: AttendanceCreate, db: Session = Depends(get_db)):
    if not db.get(Employee, payload.employee_id):
        raise HTTPException(404, "Employee not found")
    if payload.status not in {"Present", "Absent", "Leave"}:
        raise HTTPException(422, "Invalid attendance status")
    item = Attendance(**payload.model_dump())
    db.add(item)
    try:
        db.commit()
    except Exception:
        db.rollback()
        raise HTTPException(409, "Attendance may already exist for this employee and date")
    db.refresh(item)
    return item

@router.get("/attendance", response_model=list[AttendanceOut])
def list_attendance(employee_id: int | None = None, db: Session = Depends(get_db)):
    stmt = select(Attendance)
    if employee_id is not None:
        stmt = stmt.where(Attendance.employee_id == employee_id)
    return db.scalars(stmt.order_by(Attendance.attendance_date.desc())).all()

@router.post("/leaves", response_model=LeaveOut, status_code=201)
def apply_leave(payload: LeaveCreate, db: Session = Depends(get_db)):
    if not db.get(Employee, payload.employee_id):
        raise HTTPException(404, "Employee not found")
    if payload.end_date < payload.start_date:
        raise HTTPException(422, "End date must be on or after start date")
    item = LeaveRequest(**payload.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item

@router.get("/leaves", response_model=list[LeaveOut])
def list_leaves(status: str | None = None, db: Session = Depends(get_db)):
    stmt = select(LeaveRequest)
    if status:
        stmt = stmt.where(LeaveRequest.status == status)
    return db.scalars(stmt.order_by(LeaveRequest.id.desc())).all()

def change_leave_status(leave_id: int, status: str, db: Session):
    item = db.get(LeaveRequest, leave_id)
    if not item:
        raise HTTPException(404, "Leave request not found")
    item.status = status
    db.commit()
    db.refresh(item)
    return item

@router.patch("/leaves/{leave_id}/approve", response_model=LeaveOut)
def approve_leave(leave_id: int, db: Session = Depends(get_db)):
    return change_leave_status(leave_id, "Approved", db)

@router.patch("/leaves/{leave_id}/reject", response_model=LeaveOut)
def reject_leave(leave_id: int, db: Session = Depends(get_db)):
    return change_leave_status(leave_id, "Rejected", db)

@router.get("/reports/summary")
def report_summary(db: Session = Depends(get_db)):
    return {
        "total_employees": db.scalar(select(func.count(Employee.id))) or 0,
        "active_employees": db.scalar(select(func.count(Employee.id)).where(Employee.is_active.is_(True))) or 0,
        "average_salary": db.scalar(select(func.coalesce(func.avg(Employee.salary), 0))) or 0,
        "highest_salary": db.scalar(select(func.coalesce(func.max(Employee.salary), 0))) or 0,
        "total_departments": db.scalar(select(func.count(Department.id))) or 0,
    }

@router.get("/reports/department-headcount")
def department_headcount(db: Session = Depends(get_db)):
    stmt = (select(Department.name, func.count(Employee.id).label("employee_count"))
            .outerjoin(Employee, Employee.department_id == Department.id)
            .group_by(Department.id, Department.name)
            .order_by(Department.name))
    return [{"department": row.name, "employee_count": row.employee_count} for row in db.execute(stmt)]

@router.get("/reports/salary-categories")
def salary_categories(db: Session = Depends(get_db)):
    category = case(
        (Employee.salary >= 80000, "High"),
        (Employee.salary >= 40000, "Medium"),
        else_="Low",
    ).label("salary_category")
    stmt = select(Employee.name, Employee.salary, category).order_by(Employee.name)
    return [{"name": r.name, "salary": float(r.salary), "category": r.salary_category} for r in db.execute(stmt)]

@router.get("/reports/departments-without-employees")
def departments_without_employees(db: Session = Depends(get_db)):
    employee_exists = exists(select(Employee.id).where(Employee.department_id == Department.id))
    rows = db.scalars(select(Department).where(~employee_exists)).all()
    return [{"id": d.id, "name": d.name} for d in rows]
