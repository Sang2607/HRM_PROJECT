# Nếu không muốn dùng constructor thì sử dụng đoạn dưới:
# from dataclasses import dataclass
# @dataclass
from decimal import Decimal
from datetime import date


class EmployeeCreate:
    name: str
    email: str | None
    role_id: int | None
    gender: str | None
    date_of_birth: date | None
    hire_date: date | None
    termination_date: date | None
    salary: Decimal | None
    status_id: int | None
    is_active: bool | None
    experience_years: int | None
    education_level: str | None