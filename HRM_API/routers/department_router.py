from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from dependencies.database import get_db
from services.department_service import DepartmentService
from schemas.deparment import *
service = DepartmentService()
router = APIRouter()

@router.get("/department",summary="Lấy danh sách nhân viên")
def get_employees(db: Session = Depends(get_db)):
    #return {"message": "connected db success"} #test đã kết nối tới db chưa
    return service.get_all(db)

@router.post("/department/get_by_object")
def get_by_object(model: DeparmentModel,db: Session = Depends(get_db)):
    return service.get_by_object(db,model)

@router.post("/department")
def create_department(
    deparment: DeparmentCreate,
    db: Session = Depends(get_db)
):
    return service.create(db, deparment)

@router.put("/department",summary="Chỉnh sửa")
def update_deparment(
    deparment: DeparmentModel,
    db: Session = Depends(get_db)
):
    return service.update(db, Session)

@router.delete("/department/{departmentId}")
def delete_employee(
    departmentId: int, #nếu không khai báo kiểu dữ liệu mặc định sẽ là kiểu str
    db: Session = Depends(get_db)
):
    return service.delete(db, departmentId)