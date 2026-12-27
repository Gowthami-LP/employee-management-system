from datetime import date, datetime
from decimal import Decimal
from pydantic import BaseModel, ConfigDict, EmailStr, Field

class ORMModel(BaseModel):
    model_config = ConfigDict(from_attributes=True)

class DepartmentCreate(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    location: str | None = Field(default=None, max_length=100)

class DepartmentOut(ORMModel):
    id: int
    name: str
    location: str | None

class EmployeeCreate(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    email: str = Field(min_length=5, max_length=150)
    age: int = Field(ge=18)
    salary: Decimal = Field(ge=0)
    department_id: int | None = None
    joining_date: date
    is_active: bool = True

class EmployeeUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=2, max_length=100)
    email: str | None = Field(default=None, max_length=150)
    age: int | None = Field(default=None, ge=18)
    salary: Decimal | None = Field(default=None, ge=0)
    department_id: int | None = None
    is_active: bool | None = None

class EmployeeOut(ORMModel):
    id: int
    name: str
    email: str
    age: int
    salary: Decimal
    department_id: int | None
    joining_date: date
    is_active: bool

class SalaryCreate(BaseModel):
    employee_id: int
    basic_salary: Decimal = Field(ge=0)
    bonus: Decimal = Field(default=0, ge=0)
    effective_date: date

class SalaryOut(ORMModel):
    id: int
    employee_id: int
    basic_salary: Decimal
    bonus: Decimal
    effective_date: date

class AttendanceCreate(BaseModel):
    employee_id: int
    attendance_date: date
    check_in: datetime | None = None
    check_out: datetime | None = None
    status: str = "Present"

class AttendanceOut(ORMModel):
    id: int
    employee_id: int
    attendance_date: date
    check_in: datetime | None
    check_out: datetime | None
    status: str

class LeaveCreate(BaseModel):
    employee_id: int
    start_date: date
    end_date: date
    reason: str = Field(min_length=3)

class LeaveOut(ORMModel):
    id: int
    employee_id: int
    start_date: date
    end_date: date
    reason: str
    status: str
