"""API routes for salary, attendance, leave, and business reports."""

import logging
from typing import Any, Literal

from fastapi import APIRouter, Depends, HTTPException, Path, Query
from sqlalchemy import case, exists, func, select
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.models import Attendance, Department, Employee, LeaveRequest, Salary
from app.schemas import (
    AttendanceCreate,
    AttendanceOut,
    LeaveCreate,
    LeaveOut,
    SalaryCreate,
    SalaryOut,
)

logger = logging.getLogger(__name__)

router = APIRouter(tags=["Business modules"])

LeaveDecision = Literal["Approved", "Rejected"]


def commit_database_changes(db: Session, operation: str) -> None:
    """
    Commit database changes and handle database errors.

    Args:
        db: Active SQLAlchemy database session.
        operation: Description of the database operation.

    Raises:
        HTTPException: If a database constraint or operation fails.
    """
    try:
        db.commit()

    except IntegrityError as error:
        db.rollback()
        logger.exception("Database constraint failed: %s", operation)
        raise HTTPException(
            status_code=409,
            detail="The requested information conflicts with an existing record.",
        ) from error

    except SQLAlchemyError as error:
        db.rollback()
        logger.exception("Database operation failed: %s", operation)
        raise HTTPException(
            status_code=500,
            detail="A database error occurred.",
        ) from error


@router.post("/salaries", response_model=SalaryOut, status_code=201)
def create_salary(
    payload: SalaryCreate,
    db: Session = Depends(get_db),
) -> Salary:
    """
    Create a salary record for an existing employee.

    Args:
        payload: Validated salary information.
        db: Active database session.

    Returns:
        Salary: Newly created salary record.

    Raises:
        HTTPException: If the employee does not exist.
    """
    employee = db.get(Employee, payload.employee_id)

    if employee is None:
        raise HTTPException(
            status_code=404,
            detail="Employee not found.",
        )

    salary_record = Salary(**payload.model_dump())

    db.add(salary_record)
    commit_database_changes(db, "Create salary record")
    db.refresh(salary_record)

    logger.info(
        "Created salary record for employee ID %s",
        payload.employee_id,
    )

    return salary_record


@router.get("/salaries/{employee_id}", response_model=list[SalaryOut])
def get_salary_history(
    employee_id: int = Path(gt=0),
    db: Session = Depends(get_db),
) -> list[Salary]:
    """
    Retrieve salary history for a specific employee.

    Args:
        employee_id: Unique employee identifier.
        db: Active database session.

    Returns:
        list[Salary]: Salary records ordered by effective date.
    """
    salary_records = db.scalars(
        select(Salary)
        .where(Salary.employee_id == employee_id)
        .order_by(Salary.effective_date.desc())
    ).all()

    logger.info(
        "Retrieved %s salary records for employee ID %s",
        len(salary_records),
        employee_id,
    )

    return list(salary_records)


@router.post("/attendance", response_model=AttendanceOut, status_code=201)
def create_attendance(
    payload: AttendanceCreate,
    db: Session = Depends(get_db),
) -> Attendance:
    """
    Create an attendance record for an existing employee.

    Args:
        payload: Validated attendance information.
        db: Active database session.

    Returns:
        Attendance: Newly created attendance record.

    Raises:
        HTTPException: If the employee does not exist or a database
            constraint is violated.
    """
    employee = db.get(Employee, payload.employee_id)

    if employee is None:
        raise HTTPException(
            status_code=404,
            detail="Employee not found.",
        )

    attendance_record = Attendance(**payload.model_dump())

    db.add(attendance_record)
    commit_database_changes(db, "Create attendance record")
    db.refresh(attendance_record)

    logger.info(
        "Created attendance record for employee ID %s",
        payload.employee_id,
    )

    return attendance_record


@router.get("/attendance", response_model=list[AttendanceOut])
def list_attendance(
    employee_id: int | None = Query(default=None, gt=0),
    db: Session = Depends(get_db),
) -> list[Attendance]:
    """
    Retrieve attendance records with an optional employee filter.

    Args:
        employee_id: Optional employee identifier.
        db: Active database session.

    Returns:
        list[Attendance]: Attendance records ordered by date.
    """
    statement = select(Attendance)

    if employee_id is not None:
        statement = statement.where(
            Attendance.employee_id == employee_id,
        )

    attendance_records = db.scalars(statement.order_by(Attendance.attendance_date.desc())).all()

    return list(attendance_records)


@router.post("/leaves", response_model=LeaveOut, status_code=201)
def apply_leave(
    payload: LeaveCreate,
    db: Session = Depends(get_db),
) -> LeaveRequest:
    """
    Submit a leave request for an existing employee.

    Args:
        payload: Validated leave request information.
        db: Active database session.

    Returns:
        LeaveRequest: Newly created leave request.

    Raises:
        HTTPException: If the employee does not exist.
    """
    employee = db.get(Employee, payload.employee_id)

    if employee is None:
        raise HTTPException(
            status_code=404,
            detail="Employee not found.",
        )

    leave_request = LeaveRequest(**payload.model_dump())

    db.add(leave_request)
    commit_database_changes(db, "Create leave request")
    db.refresh(leave_request)

    logger.info(
        "Created leave request for employee ID %s",
        payload.employee_id,
    )

    return leave_request


@router.get("/leaves", response_model=list[LeaveOut])
def list_leaves(
    status: Literal["Pending", "Approved", "Rejected"] | None = None,
    db: Session = Depends(get_db),
) -> list[LeaveRequest]:
    """
    Retrieve leave requests with an optional status filter.

    Args:
        status: Optional leave approval status.
        db: Active database session.

    Returns:
        list[LeaveRequest]: Leave requests ordered by ID.
    """
    statement = select(LeaveRequest)

    if status is not None:
        statement = statement.where(LeaveRequest.status == status)

    leave_requests = db.scalars(statement.order_by(LeaveRequest.id.desc())).all()

    return list(leave_requests)


def change_leave_status(
    leave_id: int,
    status: LeaveDecision,
    db: Session,
) -> LeaveRequest:
    """
    Change the approval status of an existing leave request.

    Args:
        leave_id: Unique leave request identifier.
        status: New approval decision.
        db: Active database session.

    Returns:
        LeaveRequest: Updated leave request.

    Raises:
        HTTPException: If the leave request does not exist.
    """
    leave_request = db.get(LeaveRequest, leave_id)

    if leave_request is None:
        raise HTTPException(
            status_code=404,
            detail="Leave request not found.",
        )

    leave_request.status = status

    commit_database_changes(db, "Update leave request status")
    db.refresh(leave_request)

    logger.info(
        "Updated leave request %s to %s",
        leave_id,
        status,
    )

    return leave_request


@router.patch("/leaves/{leave_id}/approve", response_model=LeaveOut)
def approve_leave(
    leave_id: int = Path(gt=0),
    db: Session = Depends(get_db),
) -> LeaveRequest:
    """
    Approve an existing leave request.

    Args:
        leave_id: Unique leave request identifier.
        db: Active database session.

    Returns:
        LeaveRequest: Approved leave request.
    """
    return change_leave_status(leave_id, "Approved", db)


@router.patch("/leaves/{leave_id}/reject", response_model=LeaveOut)
def reject_leave(
    leave_id: int = Path(gt=0),
    db: Session = Depends(get_db),
) -> LeaveRequest:
    """
    Reject an existing leave request.

    Args:
        leave_id: Unique leave request identifier.
        db: Active database session.

    Returns:
        LeaveRequest: Rejected leave request.
    """
    return change_leave_status(leave_id, "Rejected", db)


@router.get("/reports/summary")
def report_summary(
    db: Session = Depends(get_db),
) -> dict[str, Any]:
    """
    Return summary information about employees and departments.

    Args:
        db: Active database session.

    Returns:
        dict[str, Any]: Employee and department summary statistics.
    """
    summary = {
        "total_employees": db.scalar(select(func.count(Employee.id))) or 0,
        "active_employees": db.scalar(
            select(func.count(Employee.id)).where(Employee.is_active.is_(True))
        )
        or 0,
        "average_salary": db.scalar(select(func.coalesce(func.avg(Employee.salary), 0))) or 0,
        "highest_salary": db.scalar(select(func.coalesce(func.max(Employee.salary), 0))) or 0,
        "total_departments": db.scalar(select(func.count(Department.id))) or 0,
    }

    logger.info("Generated employee and department summary report")

    return summary


@router.get("/reports/department-headcount")
def department_headcount(
    db: Session = Depends(get_db),
) -> list[dict[str, Any]]:
    """
    Return the employee count for each department.

    Args:
        db: Active database session.

    Returns:
        list[dict[str, Any]]: Department names and employee counts.
    """
    statement = (
        select(
            Department.name,
            func.count(Employee.id).label("employee_count"),
        )
        .outerjoin(
            Employee,
            Employee.department_id == Department.id,
        )
        .group_by(
            Department.id,
            Department.name,
        )
        .order_by(Department.name)
    )

    report_rows = db.execute(statement)

    return [
        {
            "department": row.name,
            "employee_count": row.employee_count,
        }
        for row in report_rows
    ]


@router.get("/reports/salary-categories")
def salary_categories(
    db: Session = Depends(get_db),
) -> list[dict[str, Any]]:
    """
    Group employees into salary categories.

    Args:
        db: Active database session.

    Returns:
        list[dict[str, Any]]: Employee salary and category information.
    """
    salary_category = case(
        (Employee.salary >= 80000, "High"),
        (Employee.salary >= 40000, "Medium"),
        else_="Low",
    ).label("salary_category")

    statement = select(
        Employee.name,
        Employee.salary,
        salary_category,
    ).order_by(Employee.name)

    report_rows = db.execute(statement)

    return [
        {
            "name": row.name,
            "salary": float(row.salary),
            "category": row.salary_category,
        }
        for row in report_rows
    ]


@router.get("/reports/departments-without-employees")
def departments_without_employees(
    db: Session = Depends(get_db),
) -> list[dict[str, Any]]:
    """
    Retrieve departments that do not have any employees.

    Args:
        db: Active database session.

    Returns:
        list[dict[str, Any]]: Department IDs and names.
    """
    employee_exists = exists(
        select(Employee.id).where(
            Employee.department_id == Department.id,
        )
    )

    empty_departments = db.scalars(select(Department).where(~employee_exists)).all()

    return [
        {
            "id": department.id,
            "name": department.name,
        }
        for department in empty_departments
    ]
