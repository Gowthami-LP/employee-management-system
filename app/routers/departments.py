"""API routes for department management."""

import logging

from fastapi import APIRouter, Depends, HTTPException, Path
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.models import Department
from app.schemas import DepartmentCreate, DepartmentOut

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/departments", tags=["Departments"])


def commit_department_changes(db: Session, operation: str) -> None:
    """
    Commit department changes and handle database errors.

    Args:
        db: Active SQLAlchemy database session.
        operation: Description of the department operation.

    Raises:
        HTTPException: If a database constraint or operation fails.
    """
    try:
        db.commit()

    except IntegrityError as error:
        db.rollback()
        logger.exception("Department database constraint failed: %s", operation)
        raise HTTPException(
            status_code=409,
            detail="The department information conflicts with an existing record.",
        ) from error

    except SQLAlchemyError as error:
        db.rollback()
        logger.exception("Department database operation failed: %s", operation)
        raise HTTPException(
            status_code=500,
            detail="A database error occurred.",
        ) from error


@router.post("", response_model=DepartmentOut, status_code=201)
def create_department(
    payload: DepartmentCreate,
    db: Session = Depends(get_db),
) -> Department:
    """
    Create a new department.

    Args:
        payload: Validated department information.
        db: Active database session.

    Returns:
        Department: Newly created department.

    Raises:
        HTTPException: If the department name already exists.
    """
    existing_department = db.scalar(select(Department).where(Department.name == payload.name))

    if existing_department is not None:
        raise HTTPException(
            status_code=409,
            detail="Department already exists.",
        )

    department = Department(**payload.model_dump())

    db.add(department)
    commit_department_changes(db, "Create department")
    db.refresh(department)

    logger.info("Created department with ID %s", department.id)

    return department


@router.get("", response_model=list[DepartmentOut])
def list_departments(
    db: Session = Depends(get_db),
) -> list[Department]:
    """
    Retrieve all departments ordered by department name.

    Args:
        db: Active database session.

    Returns:
        list[Department]: List of available departments.
    """
    departments = db.scalars(select(Department).order_by(Department.name)).all()

    logger.info("Retrieved %s departments", len(departments))

    return list(departments)


@router.get("/{department_id}", response_model=DepartmentOut)
def get_department(
    department_id: int = Path(gt=0),
    db: Session = Depends(get_db),
) -> Department:
    """
    Retrieve a department using its ID.

    Args:
        department_id: Unique department identifier.
        db: Active database session.

    Returns:
        Department: Requested department.

    Raises:
        HTTPException: If the department does not exist.
    """
    department = db.get(Department, department_id)

    if department is None:
        raise HTTPException(
            status_code=404,
            detail="Department not found.",
        )

    return department


@router.put("/{department_id}", response_model=DepartmentOut)
def update_department(
    payload: DepartmentCreate,
    department_id: int = Path(gt=0),
    db: Session = Depends(get_db),
) -> Department:
    """
    Update an existing department.

    Args:
        department_id: Unique department identifier.
        payload: Updated department information.
        db: Active database session.

    Returns:
        Department: Updated department.

    Raises:
        HTTPException: If the department does not exist or its name conflicts.
    """
    department = db.get(Department, department_id)

    if department is None:
        raise HTTPException(
            status_code=404,
            detail="Department not found.",
        )

    existing_department = db.scalar(
        select(Department).where(
            Department.name == payload.name,
            Department.id != department_id,
        )
    )

    if existing_department is not None:
        raise HTTPException(
            status_code=409,
            detail="Department name already exists.",
        )

    department.name = payload.name
    department.location = payload.location

    commit_department_changes(db, "Update department")
    db.refresh(department)

    logger.info("Updated department with ID %s", department_id)

    return department


@router.delete("/{department_id}", status_code=204)
def delete_department(
    department_id: int = Path(gt=0),
    db: Session = Depends(get_db),
) -> None:
    """
    Delete an existing department.

    Args:
        department_id: Unique department identifier.
        db: Active database session.

    Raises:
        HTTPException: If the department does not exist or deletion fails.
    """
    department = db.get(Department, department_id)

    if department is None:
        raise HTTPException(
            status_code=404,
            detail="Department not found.",
        )

    db.delete(department)
    commit_department_changes(db, "Delete department")

    logger.info("Deleted department with ID %s", department_id)
