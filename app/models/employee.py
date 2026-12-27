from datetime import date
from decimal import Decimal
from sqlalchemy import String, Boolean, Date, ForeignKey, Numeric, CheckConstraint, Index
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database.base import Base

class Employee(Base):
    __tablename__ = "employees"
    __table_args__ = (
        CheckConstraint("age >= 18", name="ck_employee_age_minimum"),
        CheckConstraint("salary >= 0", name="ck_employee_salary_nonnegative"),
        Index("ix_employees_name", "name"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    email: Mapped[str] = mapped_column(String(150), unique=True, nullable=False, index=True)
    age: Mapped[int] = mapped_column(nullable=False)
    salary: Mapped[Decimal] = mapped_column(Numeric(10, 2), nullable=False, default=0)
    department_id: Mapped[int | None] = mapped_column(ForeignKey("departments.id", ondelete="SET NULL"))
    joining_date: Mapped[date] = mapped_column(Date, default=date.today, nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)

    department: Mapped["Department | None"] = relationship(back_populates="employees")
    salaries: Mapped[list["Salary"]] = relationship(back_populates="employee", cascade="all, delete-orphan")
    attendance_records: Mapped[list["Attendance"]] = relationship(back_populates="employee", cascade="all, delete-orphan")
    leave_requests: Mapped[list["LeaveRequest"]] = relationship(back_populates="employee", cascade="all, delete-orphan")
