from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from dependencies.database import get_db
from services.employee_service import EmployeeService
from schemas.employee import *
router = APIRouter()
service = EmployeeService()

@router.get("/employees",summary="Lấy danh sách nhân viên")
def get_employees(db: Session = Depends(get_db)):
    #return {"message": "connected db success"} #test đã kết nối tới db chưa
    return service.get_all(db)

@router.post("/employees/get_by_object")
def get_by_object(model: EmployeeFilter,db: Session = Depends(get_db)):
    print(model)
    return service.get_by_object(db,model)

@router.post("/employees")
def create_employee(
    employee: EmployeeCreate,
    db: Session = Depends(get_db)
):
    return service.create(db, employee)
@router.post("/employees/create_list")
def create_list_employee(
    employee: list[EmployeeCreate],
    db: Session = Depends(get_db)
):
    return service.createList(db, employee)
@router.put("/employees",summary="Chỉnh sửa")
def update_employee(
    employee: EmployeeResponse,
    db: Session = Depends(get_db)
):
    return service.update(db, employee)
@router.delete("/employees/{id_employee}")
def delete_employee(
    id_employee: int, #nếu không khai báo kiểu dữ liệu mặc định sẽ là kiểu str
    db: Session = Depends(get_db)
):
    return service.delete(db, id_employee)