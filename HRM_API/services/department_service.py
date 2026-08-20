from repositories.department_repository import DepartmentRepository
from schemas.deparment import *
class DepartmentService:
    def __init__(self):
        self.repository = DepartmentRepository()

    def get_all(self, db):
        return self.repository.get_all(db)
    
    def get_by_object(self, db,model):
        return self.repository.get_by_object(db,model)

    def get_by_id(self, db, department_code):
        return self.repository.get_by_id(db, department_code)

    def create(self, db, department):
        return self.repository.create(db, department)
    
    def update(self, db, department):
            return self.repository.update(db, department)
        
    def delete(self, db, department_code):
        return self.repository.delete(db, department_code)
