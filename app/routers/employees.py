"""API routes for employee management."""

import logging
from decimal import Decimal
from typing import NoReturn

from fastapi import APIRouter, Depends, HTTPException, Path, Query
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.models import Employee
from app.schemas import EmployeeCreate, EmployeeOut, EmployeeUpdate

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/employees", tags=["Employees"])


def handle_employee_database_error(
    db: Session,
    operation: str,
    error: SQLAlchemyError,
) -> NoReturn:
    """
    Handle employee database errors and roll back pending transactions.

    Args:
        db: Active database session.
        operation: Description of the failed operation.
        error: Database exception that occurred.

    Raises:
        HTTPException: If the database operation fails.
    """
    logger.exception("Employee database operation failed: %s", operation)

    try:
        db.rollback()
    except SQLAlchemyError:
        logger.exception("Failed to roll back employee database transaction.")

    raise HTTPException(
        status_code=500,
        detail="A database error occurred while processing the employee request.",
    ) from error


def commit_employee_changes(db: Session, operation: str) -> None:
    """
    Commit employee changes and handle database errors.

    Args:
        db: Active database session.
        operation: Description of the employee operation.

    Raises:
        HTTPException: If a database constraint or operation fails.
    """
    try:
        db.commit()

    except IntegrityError as error:
        logger.exception("Employee database constraint failed: %s", operation)

        try:
            db.rollback()
        except SQLAlchemyError:
            logger.exception("Failed to roll back employee transaction.")

        raise HTTPException(
            status_code=409,
            detail="The employee information conflicts with an existing record.",
        ) from error

    except SQLAlchemyError as error:
        handle_employee_database_error(db, operation, error)


@router.post("", response_model=EmployeeOut, status_code=201)
def create_employee(
    payload: EmployeeCreate,
    db: Session = Depends(get_db),
) -> Employee:
    """
    Create a new employee after checking for duplicate email addresses.

    Args:
        payload: Validated employee creation details.
        db: Active database session.

    Returns:
        Employee: Newly created employee record.

    Raises:
        HTTPException: If the email already exists or database operation fails.
    """
    try:
        existing_employee = db.scalar(select(Employee).where(Employee.email == payload.email))

        if existing_employee is not None:
            raise HTTPException(
                status_code=409,
                detail="Email already exists.",
            )

        employee = Employee(**payload.model_dump())
        db.add(employee)

        commit_employee_changes(db, "Create employee")
        db.refresh(employee)

        logger.info("Created employee with ID %s", employee.id)

        return employee

    except HTTPException:
        raise

    except SQLAlchemyError as error:
        handle_employee_database_error(db, "Create employee", error)


@router.get("", response_model=list[EmployeeOut])
def list_employees(
    department_id: int | None = Query(default=None, gt=0),
    active: bool | None = None,
    min_salary: Decimal | None = Query(default=None, ge=0),
    search: str | None = Query(default=None, max_length=100),
    limit: int = Query(default=100, ge=1, le=500),
    offset: int = Query(default=0, ge=0),
    db: Session = Depends(get_db),
) -> list[Employee]:
    """
    Retrieve employees using optional filters and pagination.

    Args:
        department_id: Optional department ID filter.
        active: Optional employee active-status filter.
        min_salary: Optional minimum salary filter.
        search: Optional employee name search text.
        limit: Maximum number of employee records to return.
        offset: Number of employee records to skip.
        db: Active database session.

    Returns:
        list[Employee]: Matching employee records.

    Raises:
        HTTPException: If a database operation fails.
    """
    try:
        statement = select(Employee)

        if department_id is not None:
            statement = statement.where(Employee.department_id == department_id)

        if active is not None:
            statement = statement.where(Employee.is_active == active)

        if min_salary is not None:
            statement = statement.where(Employee.salary >= min_salary)

        if search:
            statement = statement.where(Employee.name.ilike(f"%{search}%"))

        employees = db.scalars(statement.order_by(Employee.id).offset(offset).limit(limit)).all()

        return list(employees)

    except SQLAlchemyError as error:
        handle_employee_database_error(db, "List employees", error)


@router.get("/{employee_id}", response_model=EmployeeOut)
def get_employee(
    employee_id: int = Path(gt=0),
    db: Session = Depends(get_db),
) -> Employee:
    """
    Retrieve one employee using the employee ID.

    Args:
        employee_id: Unique employee identifier.
        db: Active database session.

    Returns:
        Employee: Requested employee record.

    Raises:
        HTTPException: If the employee does not exist or database operation fails.
    """
    try:
        employee = db.get(Employee, employee_id)

        if employee is None:
            raise HTTPException(
                status_code=404,
                detail="Employee not found.",
            )

        return employee

    except HTTPException:
        raise

    except SQLAlchemyError as error:
        handle_employee_database_error(db, "Get employee", error)


@router.put("/{employee_id}", response_model=EmployeeOut)
def update_employee(
    payload: EmployeeUpdate,
    employee_id: int = Path(gt=0),
    db: Session = Depends(get_db),
) -> Employee:
    """
    Update the supplied fields of an existing employee.

    Args:
        employee_id: Unique employee identifier.
        payload: Validated employee update information.
        db: Active database session.

    Returns:
        Employee: Updated employee record.

    Raises:
        HTTPException: If the employee does not exist, email conflicts,
            or a database operation fails.
    """
    try:
        employee = db.get(Employee, employee_id)

        if employee is None:
            raise HTTPException(
                status_code=404,
                detail="Employee not found.",
            )

        changes = payload.model_dump(exclude_unset=True)

        if (
            changes.get("email")
            and changes["email"] != employee.email
            and db.scalar(select(Employee).where(Employee.email == changes["email"]))
        ):
            raise HTTPException(
                status_code=409,
                detail="Email already exists.",
            )

        for field_name, field_value in changes.items():
            setattr(employee, field_name, field_value)

        commit_employee_changes(db, "Update employee")
        db.refresh(employee)

        logger.info("Updated employee with ID %s", employee_id)

        return employee

    except HTTPException:
        raise

    except SQLAlchemyError as error:
        handle_employee_database_error(db, "Update employee", error)


@router.delete("/{employee_id}", status_code=204)
def delete_employee(
    employee_id: int = Path(gt=0),
    db: Session = Depends(get_db),
) -> None:
    """
    Delete an existing employee using the employee ID.

    Args:
        employee_id: Unique employee identifier.
        db: Active database session.

    Raises:
        HTTPException: If the employee does not exist or database operation fails.
    """
    try:
        employee = db.get(Employee, employee_id)

        if employee is None:
            raise HTTPException(
                status_code=404,
                detail="Employee not found.",
            )

        db.delete(employee)
        commit_employee_changes(db, "Delete employee")

        logger.info("Deleted employee with ID %s", employee_id)

    except HTTPException:
        raise

    except SQLAlchemyError as error:
        handle_employee_database_error(db, "Delete employee", error)
