"""API routes demonstrating SQL subqueries with SQLAlchemy."""

import logging
from typing import Any

from fastapi import APIRouter, Depends, HTTPException, Path
from sqlalchemy import all_, any_, delete, exists, func, select, update
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from sqlalchemy.orm import Session, aliased

from app.database import get_db
from app.models.department import Department
from app.models.employee import Employee

logger = logging.getLogger(__name__)

router = APIRouter(
    prefix="/subqueries",
    tags=["SQL Subqueries"],
)


def execute_read_query(
    db: Session,
    statement: Any,
    operation: str,
) -> Any:
    """
    Execute a database query and return its result.

    Args:
        db: Active SQLAlchemy database session.
        statement: SQLAlchemy SELECT statement to execute.
        operation: Description of the database operation for logging.

    Returns:
        Any: Result returned by the database.

    Raises:
        HTTPException: If the database query fails.
    """
    try:
        return db.execute(statement)

    except SQLAlchemyError as error:
        logger.exception("Database query failed: %s", operation)

        try:
            db.rollback()
        except SQLAlchemyError:
            logger.exception("Database rollback failed.")

        raise HTTPException(
            status_code=500,
            detail="A database error occurred while processing the request.",
        ) from error


def commit_database_changes(
    db: Session,
    statement: Any,
    operation: str,
    result_key: str,
) -> dict[str, int]:
    """
    Execute a database modification and commit the transaction.

    Args:
        db: Active SQLAlchemy database session.
        statement: SQLAlchemy UPDATE or DELETE statement.
        operation: Description of the database operation for logging.
        result_key: Response key describing the number of affected records.

    Returns:
        dict[str, int]: Number of records affected by the operation.

    Raises:
        HTTPException: If the database operation or transaction fails.
    """
    try:
        result = db.execute(statement)
        affected_records = result.rowcount or 0

        db.commit()

        logger.info(
            "%s completed successfully. Affected records: %s",
            operation,
            affected_records,
        )

        return {result_key: affected_records}

    except IntegrityError as error:
        db.rollback()
        logger.exception("Database integrity error during: %s", operation)

        raise HTTPException(
            status_code=409,
            detail="The database operation violates a data integrity constraint.",
        ) from error

    except SQLAlchemyError as error:
        db.rollback()
        logger.exception("Database operation failed: %s", operation)

        raise HTTPException(
            status_code=500,
            detail="A database error occurred while processing the request.",
        ) from error


# 1. SCALAR SUBQUERY
# Find employees whose salary is greater than the average salary.


@router.get("/above-average-salary")
def get_employees_above_average_salary(
    db: Session = Depends(get_db),
) -> list[Employee]:
    """Return employees earning more than the overall average salary."""
    average_salary = select(func.avg(Employee.salary)).scalar_subquery()

    query = select(Employee).where(Employee.salary > average_salary)

    result = execute_read_query(db, query, "Fetch employees above average salary")

    return list(result.scalars().all())


# 2. IN SUBQUERY
# Find employees who belong to departments in a particular location.


@router.get("/employees-by-location/{location}")
def get_employees_by_location(
    location: str,
    db: Session = Depends(get_db),
) -> list[Employee]:
    """Return employees belonging to departments in the specified location."""
    department_ids = select(Department.id).where(Department.location == location)

    query = select(Employee).where(Employee.department_id.in_(department_ids))

    result = execute_read_query(db, query, "Fetch employees by department location")

    return list(result.scalars().all())


# 3. NOT IN SUBQUERY
# Find employees who do not belong to departments in a location.


@router.get("/employees-not-in-location/{location}")
def get_employees_not_in_location(
    location: str,
    db: Session = Depends(get_db),
) -> list[Employee]:
    """Return employees whose departments are not in the specified location."""
    department_ids = select(Department.id).where(Department.location == location)

    query = select(Employee).where(Employee.department_id.not_in(department_ids))

    result = execute_read_query(db, query, "Fetch employees outside department location")

    return list(result.scalars().all())


# 4. EXISTS SUBQUERY
# Find departments that have at least one employee.


@router.get("/departments-with-employees")
def get_departments_with_employees(
    db: Session = Depends(get_db),
) -> list[Department]:
    """Return departments that have at least one employee."""
    employee_exists = exists(select(Employee.id).where(Employee.department_id == Department.id))

    query = select(Department).where(employee_exists)

    result = execute_read_query(db, query, "Fetch departments with employees")

    return list(result.scalars().all())


# 5. NOT EXISTS SUBQUERY
# Find departments that do not have any employees.


@router.get("/departments-without-employees")
def get_departments_without_employees(
    db: Session = Depends(get_db),
) -> list[Department]:
    """Return departments that do not have any employees."""
    employee_exists = exists(select(Employee.id).where(Employee.department_id == Department.id))

    query = select(Department).where(~employee_exists)

    result = execute_read_query(db, query, "Fetch departments without employees")

    return list(result.scalars().all())


# 6. CORRELATED SUBQUERY
# Find employees earning more than their own department's average.


@router.get("/above-department-average")
def get_employees_above_department_average(
    db: Session = Depends(get_db),
) -> list[Employee]:
    """Return employees earning more than their department's average salary."""
    department_employee = aliased(Employee)

    department_average = (
        select(func.avg(department_employee.salary))
        .where(department_employee.department_id == Employee.department_id)
        .correlate(Employee)
        .scalar_subquery()
    )

    query = select(Employee).where(Employee.salary > department_average)

    result = execute_read_query(db, query, "Fetch employees above department average")

    return list(result.scalars().all())


# 7. ANY SUBQUERY
# Find employees earning more than at least one employee
# in the selected department.


@router.get("/salary-greater-than-any/{department_id}")
def get_employees_greater_than_any(
    department_id: int = Path(gt=0),
    db: Session = Depends(get_db),
) -> list[Employee]:
    """Return employees earning more than at least one employee in a department."""
    department_salaries = select(Employee.salary).where(Employee.department_id == department_id)

    query = select(Employee).where(Employee.salary > any_(department_salaries))

    result = execute_read_query(db, query, "Fetch employees using ANY subquery")

    return list(result.scalars().all())


# 8. ALL SUBQUERY
# Find employees earning more than every employee
# in the selected department.


@router.get("/salary-greater-than-all/{department_id}")
def get_employees_greater_than_all(
    department_id: int = Path(gt=0),
    db: Session = Depends(get_db),
) -> list[Employee]:
    """Return employees earning more than every employee in a department."""
    department_salaries = select(Employee.salary).where(Employee.department_id == department_id)

    query = select(Employee).where(Employee.salary > all_(department_salaries))

    result = execute_read_query(db, query, "Fetch employees using ALL subquery")

    return list(result.scalars().all())


# 9. SUBQUERY IN FROM
# Calculate average salary for each department using a derived table.


@router.get("/department-average-salaries")
def get_department_average_salaries(
    db: Session = Depends(get_db),
) -> list[dict[str, Any]]:
    """Return the average salary for each department."""
    department_salary = (
        select(
            Employee.department_id.label("department_id"),
            func.avg(Employee.salary).label("average_salary"),
        )
        .group_by(Employee.department_id)
        .subquery()
    )

    query = select(department_salary)

    result = execute_read_query(db, query, "Calculate department average salaries")

    return [dict(row) for row in result.mappings().all()]


# 10. MAX SUBQUERY
# Find employees earning the highest salary.


@router.get("/highest-paid-employees")
def get_highest_paid_employees(
    db: Session = Depends(get_db),
) -> list[Employee]:
    """Return employees earning the highest salary."""
    highest_salary = select(func.max(Employee.salary)).scalar_subquery()

    query = select(Employee).where(Employee.salary == highest_salary)

    result = execute_read_query(db, query, "Fetch highest-paid employees")

    return list(result.scalars().all())


# 11. MIN SUBQUERY
# Find employees earning the lowest salary.


@router.get("/lowest-paid-employees")
def get_lowest_paid_employees(
    db: Session = Depends(get_db),
) -> list[Employee]:
    """Return employees earning the lowest salary."""
    lowest_salary = select(func.min(Employee.salary)).scalar_subquery()

    query = select(Employee).where(Employee.salary == lowest_salary)

    result = execute_read_query(db, query, "Fetch lowest-paid employees")

    return list(result.scalars().all())


# 12. COUNT SUBQUERY
# Find departments having more than three employees.


@router.get("/departments-with-more-than-three-employees")
def get_departments_with_more_than_three_employees(
    db: Session = Depends(get_db),
) -> list[Department]:
    """Return departments that have more than three employees."""
    employee_count = (
        select(func.count(Employee.id))
        .where(Employee.department_id == Department.id)
        .correlate(Department)
        .scalar_subquery()
    )

    query = select(Department).where(employee_count > 3)

    result = execute_read_query(db, query, "Fetch departments with more than three employees")

    return list(result.scalars().all())


# 13. GROUP BY AND HAVING
# Find departments whose average salary is greater than 50000.


@router.get("/departments-with-high-average-salary")
def get_departments_with_high_average_salary(
    db: Session = Depends(get_db),
) -> list[dict[str, Any]]:
    """Return departments whose average employee salary exceeds 50000."""
    query = (
        select(
            Employee.department_id,
            func.avg(Employee.salary).label("average_salary"),
        )
        .group_by(Employee.department_id)
        .having(func.avg(Employee.salary) > 50000)
    )

    result = execute_read_query(db, query, "Fetch departments with high average salary")

    return [dict(row) for row in result.mappings().all()]


# 14. NESTED SUBQUERY
# Find employees belonging to the department
# with the highest average salary.


@router.get("/employees-in-highest-average-department")
def get_employees_in_highest_average_department(
    db: Session = Depends(get_db),
) -> list[Employee]:
    """Return employees belonging to the department with the highest average salary."""
    department_averages = (
        select(
            Employee.department_id.label("department_id"),
            func.avg(Employee.salary).label("average_salary"),
        )
        .group_by(Employee.department_id)
        .subquery()
    )

    highest_average = select(func.max(department_averages.c.average_salary)).scalar_subquery()

    highest_department_ids = select(department_averages.c.department_id).where(
        department_averages.c.average_salary == highest_average
    )

    query = select(Employee).where(Employee.department_id.in_(highest_department_ids))

    result = execute_read_query(db, query, "Fetch employees in highest-average department")

    return list(result.scalars().all())


# 15. UPDATE WITH SUBQUERY
# Increase the salary of employees earning below
# the overall average salary by 10%.


@router.put("/increase-below-average-salaries")
def increase_below_average_salaries(
    db: Session = Depends(get_db),
) -> dict[str, int]:
    """Increase salaries by 10% for employees earning below the overall average."""
    average_salary = select(func.avg(Employee.salary)).scalar_subquery()

    statement = (
        update(Employee)
        .where(Employee.salary < average_salary)
        .values(salary=Employee.salary * 1.10)
    )

    return commit_database_changes(
        db,
        statement,
        "Increase below-average employee salaries",
        "updated_employees",
    )


# 16. DELETE WITH SUBQUERY
# Delete employees belonging to departments
# that do not have an assigned location.


@router.delete("/employees-without-department-location")
def delete_employees_without_department_location(
    db: Session = Depends(get_db),
) -> dict[str, int]:
    """Delete employees belonging to departments without an assigned location."""
    departments_without_location = select(Department.id).where(Department.location.is_(None))

    statement = delete(Employee).where(Employee.department_id.in_(departments_without_location))

    return commit_database_changes(
        db,
        statement,
        "Delete employees without department locations",
        "deleted_employees",
    )
