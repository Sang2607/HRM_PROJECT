from sqlalchemy import Column, Integer, String,Boolean,Numeric, Date
from database.base import Base
from sqlalchemy.dialects.mssql import NVARCHAR
class Employee(Base):
    __tablename__  = "employee"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(NVARCHAR(100), nullable=False)
    email = Column(String(100))
    role_id = Column(Integer)
    gender = Column(NVARCHAR(20))
    date_of_birth = Column(Date)
    hire_date = Column(Date)
    termination_date = Column(Date, nullable=True) # ngày chấm dứt
    salary = Column(Numeric(18, 2))
    status_id = Column(Integer)
    is_active = Column(Boolean)
    experience_years = Column(Integer)
    education_level = Column(String(50))