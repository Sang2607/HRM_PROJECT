from sqlalchemy import Column, Integer, String,Boolean
from database.base import Base
from sqlalchemy.dialects.mssql import NVARCHAR
class Department(Base):
    __tablename__  = "department"
    id = Column(Integer, primary_key=True, index=True)
    department_code = Column(String(50),unique=True, nullable=False)
    department_name = Column(NVARCHAR(100),unique=True, nullable=False)
    description = Column(String(500))
    status_id = Column(Integer)
    is_active = Column(Boolean, default=True)