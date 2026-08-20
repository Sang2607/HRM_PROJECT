from sqlalchemy import Column, Integer, String,Boolean
from database.base import Base
from sqlalchemy.dialects.mssql import NVARCHAR
class DepartmentRole(Base):
    __tablename__  = "department_role"
    id = Column(Integer, primary_key=True, index=True)
    department_code = Column(String(50))
    role_name = Column(NVARCHAR(100), nullable=False)
    description = Column(NVARCHAR(500))
    status_id = Column(Integer)