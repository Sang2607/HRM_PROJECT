from fastapi import FastAPI
from database.connection import engine
from database.base import Base
from routers.employee_router import router as Employee
from routers.department_router import router as Department
from routers.departmentRole_router import router as DepartmentRole

#from models import employee, department, user

app = FastAPI()
app.include_router(
    Employee,
    tags=["Employee"]
)
app.include_router(
    Department,
    tags=["Department"]
)
app.include_router(
    DepartmentRole,
    tags=["DepartmentRole"]
)

Base.metadata.create_all(bind=engine)
#chạy (local): uvicorn main:app --reload (lưu ý vì tham số reload => mỗi lần save sẽ tự động reload api l)
#Nết có ip cụ thể chạy : uvicorn main:app --host "ip của bạn (vd 10.10.2.199)" --port "port của bạn (vd:800)"
#xong mở: http://127.0.0.1:8000/docs