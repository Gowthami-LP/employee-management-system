
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select, func, exists, update, delete, any_, all_
from sqlalchemy.orm import Session, aliased

from app.database import get_db
from app.models.employee import Employee
from app.models.department import Department

router = APIRouter(
    prefix="/subqueries",
    tags=["SQL Subqueries"],
)


# 1. SCALAR SUBQUERY
# Find employees whose salary is greater than the average salary.

@router.get("/above-average-salary")
def get_employees_above_average_salary(db: Session = Depends(get_db)):
    average_salary = (
        select(func.avg(Employee.salary))
        .scalar_subquery()
    )

    query = select(Employee).where(
        Employee.salary > average_salary
    )

    return db.scalars(query).all()


# 2. IN SUBQUERY
# Find employees who belong to departments in a particular location.

@router.get("/employees-by-location/{location}")
def get_employees_by_location(
    location: str,
    db: Session = Depends(get_db),
):
    department_ids = select(Department.id).where(
        Department.location == location
    )

    query = select(Employee).where(
        Employee.department_id.in_(department_ids)
    )

    return db.scalars(query).all()


# 3. NOT IN SUBQUERY
# Find employees who do not belong to departments in a location.

@router.get("/employees-not-in-location/{location}")
def get_employees_not_in_location(
    location: str,
    db: Session = Depends(get_db),
):
    department_ids = select(Department.id).where(
        Department.location == location
    )

    query = select(Employee).where(
        Employee.department_id.not_in(department_ids)
    )

    return db.scalars(query).all()


# 4. EXISTS SUBQUERY
# Find departments that have at least one employee.

@router.get("/departments-with-employees")
def get_departments_with_employees(db: Session = Depends(get_db)):
    employee_exists = exists(
        select(Employee.id).where(
            Employee.department_id == Department.id
        )
    )

    query = select(Department).where(employee_exists)

    return db.scalars(query).all()


# 5. NOT EXISTS SUBQUERY
# Find departments that do not have any employees.

@router.get("/departments-without-employees")
def get_departments_without_employees(db: Session = Depends(get_db)):
    employee_exists = exists(
        select(Employee.id).where(
            Employee.department_id == Department.id
        )
    )

    query = select(Department).where(~employee_exists)

    return db.scalars(query).all()


# 6. CORRELATED SUBQUERY
# Find employees earning more than their own department's average.

@router.get("/above-department-average")
def get_employees_above_department_average(
    db: Session = Depends(get_db),
):
    department_employee = aliased(Employee)

    department_average = (
        select(func.avg(department_employee.salary))
        .where(
            department_employee.department_id
            == Employee.department_id
        )
        .correlate(Employee)
        .scalar_subquery()
    )

    query = select(Employee).where(
        Employee.salary > department_average
    )

    return db.scalars(query).all()


# 7. ANY SUBQUERY
# Find employees earning more than at least one employee
# in the selected department.

@router.get("/salary-greater-than-any/{department_id}")
def get_employees_greater_than_any(
    department_id: int,
    db: Session = Depends(get_db),
):
    department_salaries = select(Employee.salary).where(
        Employee.department_id == department_id
    )

    query = select(Employee).where(
        Employee.salary > any_(department_salaries)
    )

    return db.scalars(query).all()


# 8. ALL SUBQUERY
# Find employees earning more than every employee
# in the selected department.

@router.get("/salary-greater-than-all/{department_id}")
def get_employees_greater_than_all(
    department_id: int,
    db: Session = Depends(get_db),
):
    department_salaries = select(Employee.salary).where(
        Employee.department_id == department_id
    )

    query = select(Employee).where(
        Employee.salary > all_(department_salaries)
    )

    return db.scalars(query).all()


# 9. SUBQUERY IN FROM
# Calculate average salary for each department using a derived table.

@router.get("/department-average-salaries")
def get_department_average_salaries(
    db: Session = Depends(get_db),
):
    department_salary = (
        select(
            Employee.department_id.label("department_id"),
            func.avg(Employee.salary).label("average_salary"),
        )
        .group_by(Employee.department_id)
        .subquery()
    )

    query = select(department_salary)

    return db.execute(query).mappings().all()


# 10. MAX SUBQUERY
# Find employees earning the highest salary.

@router.get("/highest-paid-employees")
def get_highest_paid_employees(db: Session = Depends(get_db)):
    highest_salary = (
        select(func.max(Employee.salary))
        .scalar_subquery()
    )

    query = select(Employee).where(
        Employee.salary == highest_salary
    )

    return db.scalars(query).all()


# 11. MIN SUBQUERY
# Find employees earning the lowest salary.

@router.get("/lowest-paid-employees")
def get_lowest_paid_employees(db: Session = Depends(get_db)):
    lowest_salary = (
        select(func.min(Employee.salary))
        .scalar_subquery()
    )

    query = select(Employee).where(
        Employee.salary == lowest_salary
    )

    return db.scalars(query).all()


# 12. COUNT SUBQUERY
# Find departments having more than three employees.

@router.get("/departments-with-more-than-three-employees")
def get_departments_with_more_than_three_employees(
    db: Session = Depends(get_db),
):
    employee_count = (
        select(func.count(Employee.id))
        .where(Employee.department_id == Department.id)
        .correlate(Department)
        .scalar_subquery()
    )

    query = select(Department).where(employee_count > 3)

    return db.scalars(query).all()


# 13. GROUP BY AND HAVING
# Find departments whose average salary is greater than 50000.

@router.get("/departments-with-high-average-salary")
def get_departments_with_high_average_salary(
    db: Session = Depends(get_db),
):
    query = (
        select(
            Employee.department_id,
            func.avg(Employee.salary).label("average_salary"),
        )
        .group_by(Employee.department_id)
        .having(func.avg(Employee.salary) > 50000)
    )

    return db.execute(query).mappings().all()


# 14. NESTED SUBQUERY
# Find employees belonging to the department
# with the highest average salary.

@router.get("/employees-in-highest-average-department")
def get_employees_in_highest_average_department(
    db: Session = Depends(get_db),
):
    department_averages = (
        select(
            Employee.department_id.label("department_id"),
            func.avg(Employee.salary).label("average_salary"),
        )
        .group_by(Employee.department_id)
        .subquery()
    )

    highest_average = (
        select(func.max(department_averages.c.average_salary))
        .scalar_subquery()
    )

    highest_department_ids = select(
        department_averages.c.department_id
    ).where(
        department_averages.c.average_salary == highest_average
    )

    query = select(Employee).where(
        Employee.department_id.in_(highest_department_ids)
    )

    return db.scalars(query).all()


# 15. UPDATE WITH SUBQUERY
# Increase the salary of employees earning below
# the overall average salary by 10%.

def increase_below_average_salaries(db: Session):
    average_salary = (
        select(func.avg(Employee.salary))
        .scalar_subquery()
    )

    statement = (
        update(Employee)
        .where(Employee.salary < average_salary)
        .values(salary=Employee.salary * 1.10)
    )

    result = db.execute(statement)
    db.commit()

    return {"updated_employees": result.rowcount}


# 16. DELETE WITH SUBQUERY
# Delete employees belonging to departments
# that do not have an assigned location.

def delete_employees_without_department_location(db: Session):
    departments_without_location = select(
        Department.id
    ).where(
        Department.location.is_(None)
    )

    statement = delete(Employee).where(
        Employee.department_id.in_(departments_without_location)
    )

    result = db.execute(statement)
    db.commit()

    return {"deleted_employees": result.rowcount}
