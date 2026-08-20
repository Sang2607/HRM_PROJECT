from repositories.departmentRole_repository import DepartmentRoleRepository
from schemas.deparmentRole import *
class DepartmentRoleService:
    def __init__(self):
        self.repository = DepartmentRoleRepository()
    def get_all(self, db):
        return self.repository.get_all(db)
    def createList(self, db, employees: list[DeparmentRoleCreateModel]):
            return self.repository.createList(db, employees)
    def get_by_object(self, db,model):
        return self.repository.get_by_object(db,model)
