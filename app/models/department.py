"""Department database model."""

from typing import TYPE_CHECKING

from sqlalchemy import CheckConstraint, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base

if TYPE_CHECKING:
    from app.models.employee import Employee


class Department(Base):
    """Store department information and associated employee records."""

    __tablename__ = "departments"

    __table_args__ = (
        CheckConstraint(
            "length(trim(name)) >= 2",
            name="ck_department_name_minimum",
        ),
    )

    id: Mapped[int] = mapped_column(primary_key=True)

    name: Mapped[str] = mapped_column(
        String(100),
        unique=True,
        nullable=False,
    )

    location: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True,
    )

    employees: Mapped[list["Employee"]] = relationship(
        back_populates="department",
    )
