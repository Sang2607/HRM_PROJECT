#pydantic
#Kiểm tra dữ liệu đầu vào (Validation)
#Ép kiểu dữ liệu (Type Conversion)
#Serialize/Deserialize JSON ↔ Object Python
from datetime import date
from decimal import Decimal
from typing import Optional
from pydantic import BaseModel, ConfigDict, Field

class EmployeeFilter(BaseModel):
    id: Optional[int] = None
    name: Optional[str] = None
    email: Optional[str] = None
    role_id: Optional[int] = None
    gender: Optional[str] = None
    date_of_birth: Optional[date] = None
    hire_date: Optional[date] = None
    termination_date: Optional[date] = None
    salary: Optional[Decimal] = None
    status_id: Optional[int] = None
    is_active: Optional[bool] = None
    experience_years: Optional[int] = None
    education_level: Optional[str] = None


class EmployeeCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    email: Optional[str] = None
    role_id: Optional[int] = None
    gender: Optional[str] = None
    date_of_birth: Optional[date] = None
    hire_date: Optional[date] = None
    termination_date: Optional[date] = None
    salary: Optional[Decimal] = None
    status_id: Optional[int] = None
    is_active: Optional[bool] = True
    experience_years: Optional[int] = None
    education_level: Optional[str] = None


class EmployeeResponse(BaseModel):
    id: int
    name: str
    email: Optional[str] = None
    role_id: Optional[int] = None
    gender: Optional[str] = None
    date_of_birth: Optional[date] = None
    hire_date: Optional[date] = None
    termination_date: Optional[date] = None
    salary: Optional[Decimal] = None
    status_id: Optional[int] = None
    is_active: Optional[bool] = None
    experience_years: Optional[int] = None
    education_level: Optional[str] = None
    model_config = ConfigDict(
        from_attributes=True
    )