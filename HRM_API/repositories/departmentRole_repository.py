from sqlalchemy.orm import Session
from models.department_role import DepartmentRole
from schemas.deparmentRole import *

class DepartmentRoleRepository:

    def get_all(self, db: Session):
        return db.query(DepartmentRole).all()
    
    def createList(self, db: Session, role: list[DeparmentRoleCreateModel]):
            db_DepartmentRole = [
                DepartmentRole(
                    department_code=emp.department_code,
                    role_name=emp.role_name,
                    description=emp.description,
                    status_id=emp.status_id
                )
                for emp in role
            ]
            db.add_all(db_DepartmentRole)
            db.commit()
            for x in db_DepartmentRole:
                db.refresh(x)

            return db_DepartmentRole
    
    def get_by_object(self, db: Session, model: DeparmentRoleModel):
        query = db.query(DepartmentRole) 
        data = model.model_dump(exclude_none=True)
        for key, value in data.items():
            if isinstance(value, str) and value.strip() == "": # sử lý truyền ""
                continue
            query = query.filter(getattr(DepartmentRole, key) == value)

        return query.all() # thực thi sql

departmentRole_repository = DepartmentRoleRepository()