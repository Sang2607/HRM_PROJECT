from sqlalchemy import Column, Integer, String,Boolean,ForeignKey
from database.base import Base

class User(Base):
    __tablename__  = "user"
    id = Column(Integer, primary_key=True, index=True)

    username = Column(String(50),  nullable=False)

    password_hash = Column(String(255), nullable=False)

    email = Column(String(100))

    employee_id = Column(Integer)
    status_id = Column(Integer)
    is_active = Column(Boolean, default=True)