"""Salary database model."""

from datetime import date
from decimal import Decimal
from typing import TYPE_CHECKING

from sqlalchemy import (
    CheckConstraint,
    Date,
    ForeignKey,
    Numeric,
    UniqueConstraint,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base

if TYPE_CHECKING:
    from app.models.employee import Employee


class Salary(Base):
    """Store employee salary history."""

    __tablename__ = "salaries"

    __table_args__ = (
        CheckConstraint(
            "basic_salary >= 0",
            name="ck_basic_salary_nonnegative",
        ),
        CheckConstraint(
            "bonus >= 0",
            name="ck_bonus_nonnegative",
        ),
        UniqueConstraint(
            "employee_id",
            "effective_date",
            name="uq_salary_employee_effective_date",
        ),
    )

    id: Mapped[int] = mapped_column(primary_key=True)

    employee_id: Mapped[int] = mapped_column(
        ForeignKey("employees.id", ondelete="CASCADE"),
        nullable=False,
    )

    basic_salary: Mapped[Decimal] = mapped_column(
        Numeric(10, 2),
        nullable=False,
    )

    bonus: Mapped[Decimal] = mapped_column(
        Numeric(10, 2),
        default=0,
        nullable=False,
    )

    effective_date: Mapped[date] = mapped_column(
        Date,
        nullable=False,
    )

    employee: Mapped["Employee"] = relationship(
        back_populates="salaries",
    )
