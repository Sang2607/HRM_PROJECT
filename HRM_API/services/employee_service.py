from repositories.employee_repository import EmployeeRepository
from schemas.employee import *
class EmployeeService:
    def __init__(self):
        self.repository = EmployeeRepository()

    def get_all(self, db):
        return self.repository.get_all(db)
    
    def get_by_object(self, db,model):
        return self.repository.get_by_object(db,model)

    def get_by_id(self, db, employee_id):
        return self.repository.get_by_id(db, employee_id)

    def create(self, db, employee):
        return self.repository.create(db, employee)

    def createList(self, db, employees: list[EmployeeCreate]):
        return self.repository.createList(db, employees)
    
    def update(self, db, employee):
        return self.repository.update(db, employee)
    
    def delete(self, db, employee_id):
        return self.repository.delete(db, employee_id)