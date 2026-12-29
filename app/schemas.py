"""Pydantic schemas for Employee Management System API validation."""

from datetime import date, datetime
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field, model_validator


class ORMModel(BaseModel):
    """Base schema for converting SQLAlchemy objects into Pydantic models."""

    model_config = ConfigDict(from_attributes=True)


class DepartmentCreate(BaseModel):
    """Schema for creating a department."""

    name: str = Field(
        min_length=2,
        max_length=100,
        description="Name of the department.",
    )
    location: str | None = Field(
        default=None,
        max_length=100,
        description="Physical location of the department.",
    )


class DepartmentOut(ORMModel):
    """Schema for returning department details."""

    id: int
    name: str
    location: str | None


class EmployeeCreate(BaseModel):
    """Schema for creating a new employee."""

    name: str = Field(min_length=2, max_length=100)
    email: EmailStr
    age: int = Field(ge=18)
    salary: Decimal = Field(ge=0)
    department_id: int | None = Field(default=None, gt=0)
    joining_date: date
    is_active: bool = True


class EmployeeUpdate(BaseModel):
    """Schema for updating existing employee information."""

    name: str | None = Field(default=None, min_length=2, max_length=100)
    email: EmailStr | None = None
    age: int | None = Field(default=None, ge=18)
    salary: Decimal | None = Field(default=None, ge=0)
    department_id: int | None = Field(default=None, gt=0)
    is_active: bool | None = None

    @model_validator(mode="after")
    def validate_update_fields(self) -> "EmployeeUpdate":
        """
        Ensure that at least one employee field is provided for updating.

        Returns:
            EmployeeUpdate: Validated employee update data.

        Raises:
            ValueError: If no update fields are provided.
        """
        if not self.model_fields_set:
            raise ValueError("At least one field must be provided for update.")

        return self


class EmployeeOut(ORMModel):
    """Schema for returning employee details."""

    id: int
    name: str
    email: EmailStr
    age: int
    salary: Decimal
    department_id: int | None
    joining_date: date
    is_active: bool


class SalaryCreate(BaseModel):
    """Schema for creating an employee salary record."""

    employee_id: int = Field(gt=0)
    basic_salary: Decimal = Field(ge=0)
    bonus: Decimal = Field(default=0, ge=0)
    effective_date: date


class SalaryOut(ORMModel):
    """Schema for returning employee salary details."""

    id: int
    employee_id: int
    basic_salary: Decimal
    bonus: Decimal
    effective_date: date


class AttendanceCreate(BaseModel):
    """Schema for recording employee attendance."""

    employee_id: int = Field(gt=0)
    attendance_date: date
    check_in: datetime | None = None
    check_out: datetime | None = None
    status: Literal["Present", "Absent", "Late", "Half Day"] = "Present"

    @model_validator(mode="after")
    def validate_attendance_times(self) -> "AttendanceCreate":
        """
        Ensure the check-out time is later than the check-in time.

        Returns:
            AttendanceCreate: Validated attendance information.

        Raises:
            ValueError: If check-out is not later than check-in.
        """
        if self.check_in and self.check_out and self.check_out <= self.check_in:
            raise ValueError("Check-out time must be later than check-in time.")

        return self


class AttendanceOut(ORMModel):
    """Schema for returning employee attendance details."""

    id: int
    employee_id: int
    attendance_date: date
    check_in: datetime | None
    check_out: datetime | None
    status: str


class LeaveCreate(BaseModel):
    """Schema for submitting an employee leave request."""

    employee_id: int = Field(gt=0)
    start_date: date
    end_date: date
    reason: str = Field(min_length=3)

    @model_validator(mode="after")
    def validate_leave_dates(self) -> "LeaveCreate":
        """
        Ensure the leave end date is not earlier than the start date.

        Returns:
            LeaveCreate: Validated leave request.

        Raises:
            ValueError: If the leave date range is invalid.
        """
        if self.end_date < self.start_date:
            raise ValueError("Leave end date cannot be earlier than start date.")

        return self


class LeaveOut(ORMModel):
    """Schema for returning employee leave details."""

    id: int
    employee_id: int
    start_date: date
    end_date: date
    reason: str
    status: str
