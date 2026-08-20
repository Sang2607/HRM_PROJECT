# Nếu không muốn dùng constructor thì sử dụng đoạn dưới:
# from dataclasses import dataclass
# @dataclass
from decimal import Decimal
from decimal import Decimal
from datetime import date
class EmployeeVwModel:
    display = {
        "id": "Mã",
        "name": "Tên",
        "email": "Email",
        "role_id": "Chức vụ",
        "gender": "Giới tính",
        "date_of_birth": "Ngày sinh",
        "hire_date": "Ngày vào làm",
        "termination_date": "Ngày nghỉ",
        "salary": "Lương",
        "status_id": "Trạng thái",
        "is_active": "Hoạt động",
        "experience_years": "Số năm kinh nghiệm",
        "education_level": "Trình độ học vấn"
    }

    def __init__(
        self,
        id: int,
        name: str,
        email: str | None,
        role_id: int | None,
        gender: str | None,
        date_of_birth: date | None,
        hire_date: date | None,
        termination_date: date | None,
        salary: Decimal | None,
        status_id: int | None,
        is_active: bool | None,
        experience_years: int | None,
        education_level: str | None
    ):
        self.id = id
        self.name = name
        self.email = email
        self.role_id = role_id
        self.gender = gender
        self.date_of_birth = date_of_birth
        self.hire_date = hire_date
        self.termination_date = termination_date
        self.salary = salary
        self.status_id = status_id
        self.is_active = is_active
        self.experience_years = experience_years
        self.education_level = education_level

        
class EmployeeCreate():
    name: str
    email: str
    salary: Decimal
    is_active: bool