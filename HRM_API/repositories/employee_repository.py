from sqlalchemy.orm import Session

from models.employee import Employee
from schemas.employee import *

class EmployeeRepository:

    def get_all(self, db: Session):
        return db.query(Employee).all()

    def get_by_id(self, db: Session, employee_id: int):
        return (
            db.query(Employee)
            .filter(Employee.id == employee_id)
            .first()
        )
    
    def get_by_object(self, db: Session, model: EmployeeFilter):
        query = db.query(Employee) #đoạn này SQL chưa thực thi
        data = model.model_dump(exclude_none=True)
        for key, value in data.items():
            if isinstance(value, str) and value.strip() == "": # sử lý truyền ""
                continue
            query = query.filter(getattr(Employee, key) == value)

        return query.all() # thực thi sql

    def create(self, db: Session, employee: EmployeeCreate):
        db_employee = Employee(
            name=employee.name,
            email=employee.email,
            role_id=employee.role_id,
            gender=employee.gender,
            date_of_birth=employee.date_of_birth,
            hire_date=employee.hire_date,
            termination_date=employee.termination_date,
            salary=employee.salary,
            status_id=employee.status_id,
            is_active=employee.is_active,
            experience_years=employee.experience_years,
            education_level=employee.education_level
        )

        db.add(db_employee)
        db.commit()
        db.refresh(db_employee)

        return db_employee
    
    def createList(
        self,
        db: Session,
        employees: list[EmployeeCreate]
    ):
        db_employees = [
            Employee(
                name=emp.name,
                email=emp.email,
                role_id=emp.role_id,
                gender=emp.gender,
                date_of_birth=emp.date_of_birth,
                hire_date=emp.hire_date,
                termination_date=emp.termination_date,
                salary=emp.salary,
                status_id=emp.status_id,
                is_active=emp.is_active,
                experience_years=emp.experience_years,
                education_level=emp.education_level
            )
            for emp in employees
        ]

        db.add_all(db_employees)
        db.commit()

        for emp in db_employees:
            db.refresh(emp)

        return db_employees
        
    def update(
        self,
        db: Session,
        employee: EmployeeResponse
    ):
        db_employee = (
            db.query(Employee)
            .filter(Employee.id == employee.id)
            .first()
        )

        if db_employee is None:
            return None

        db_employee.name = employee.name
        db_employee.email = employee.email
        db_employee.role_id = employee.role_id
        db_employee.gender = employee.gender
        db_employee.date_of_birth = employee.date_of_birth
        db_employee.hire_date = employee.hire_date
        db_employee.termination_date = employee.termination_date
        db_employee.salary = employee.salary
        db_employee.status_id = employee.status_id
        db_employee.is_active = employee.is_active
        db_employee.experience_years = employee.experience_years
        db_employee.education_level = employee.education_level

        db.commit()
        db.refresh(db_employee)

        return db_employee

    def delete(self, db: Session, employee_id: int):
        employee = self.get_by_id(db, employee_id)

        if not employee:
            return None

        db.delete(employee)
        db.commit()

        return employee
employee_repository = EmployeeRepository()