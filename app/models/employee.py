"""Employee database model."""

from datetime import date
from decimal import Decimal
from typing import TYPE_CHECKING

from sqlalchemy import (
    Boolean,
    CheckConstraint,
    Date,
    ForeignKey,
    Index,
    Numeric,
    String,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base

if TYPE_CHECKING:
    from app.models.attendance import Attendance
    from app.models.department import Department
    from app.models.leave import LeaveRequest
    from app.models.salary import Salary


class Employee(Base):
    """Store employee details and related records."""

    __tablename__ = "employees"

    __table_args__ = (
        CheckConstraint("age >= 18", name="ck_employee_age_minimum"),
        CheckConstraint("salary >= 0", name="ck_employee_salary_nonnegative"),
        CheckConstraint("length(trim(name)) >= 2", name="ck_employee_name_minimum"),
        CheckConstraint("length(trim(email)) >= 5", name="ck_employee_email_minimum"),
        Index("ix_employees_name", "name"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)

    name: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    email: Mapped[str] = mapped_column(
        String(150),
        unique=True,
        nullable=False,
        index=True,
    )

    age: Mapped[int] = mapped_column(nullable=False)

    salary: Mapped[Decimal] = mapped_column(
        Numeric(10, 2),
        nullable=False,
        default=0,
    )

    department_id: Mapped[int | None] = mapped_column(
        ForeignKey("departments.id", ondelete="SET NULL"),
    )

    joining_date: Mapped[date] = mapped_column(
        Date,
        default=date.today,
        nullable=False,
    )

    is_active: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        nullable=False,
    )

    department: Mapped["Department | None"] = relationship(
        back_populates="employees",
    )

    salaries: Mapped[list["Salary"]] = relationship(
        back_populates="employee",
        cascade="all, delete-orphan",
    )

    attendance_records: Mapped[list["Attendance"]] = relationship(
        back_populates="employee",
        cascade="all, delete-orphan",
    )

    leave_requests: Mapped[list["LeaveRequest"]] = relationship(
        back_populates="employee",
        cascade="all, delete-orphan",
    )
