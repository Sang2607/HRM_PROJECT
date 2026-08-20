from sqlalchemy.orm import Session
from models.department import Department
from schemas.deparment import *

class DepartmentRepository:

    def get_all(self, db: Session):
        return db.query(Department).all()

    def get_by_id(self, db: Session, Id: int):
        return (
            db.query(Department)
            .filter(Department.id == Id)
            .first()
        )
    
    def get_by_object(self, db: Session, model: DeparmentModel):
        query = db.query(Department) #đoạn này SQL chưa thực thi
        data = model.model_dump(exclude_none=True)
        for key, value in data.items():
            if isinstance(value, str) and value.strip() == "": # sử lý truyền ""
                continue
            query = query.filter(getattr(Department, key) == value)

        return query.all() # thực thi sql

    def create(self, db: Session, model: DeparmentCreate):
        db_model = Department(
            department_code=model.department_code,
            department_name=model.department_name,
            description=model.description,
            is_active=model.is_active
        )
        print(db_model)
        db.add(db_model)
        db.commit()
        db.refresh(db_model)

        return db_model
    def update(self, db: Session, model: DeparmentModel):
        db_deparment = Department(
            id=model.id,
            department_code=model.department_code,
            department_name=model.department_name,
            description=model.description,
            is_active = model.is_active
        )
        print(db_deparment)
        db.commit()
        db.refresh(db_deparment)
        return db_deparment
    def delete(self, db: Session, department_code: int):
            departmen = self.get_by_id(db, department_code)
            if not departmen:
                return None
            db.delete(departmen)
            db.commit()
            return departmen
department_repository = DepartmentRepository()