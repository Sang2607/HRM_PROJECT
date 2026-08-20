from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from dependencies.database import get_db
from services.departmentRole_service import DepartmentRoleService
from schemas.deparmentRole import *
service = DepartmentRoleService()
router = APIRouter()

@router.get("/department_role",summary="Lấy danh sách nhân viên")
def get_department_role(db: Session = Depends(get_db)):
    #return {"message": "connected db success"} #test đã kết nối tới db chưa
    return service.get_all(db)

@router.post("/department_role/get_by_object")
def get_by_object(model: DeparmentRoleModel,db: Session = Depends(get_db)):
    return service.get_by_object(db,model)

@router.post("/department_role/create_list")
def create_list_department_role(
    model: list[DeparmentRoleCreateModel],
    db: Session = Depends(get_db)
):
    return service.createList(db, model)