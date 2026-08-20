from pydantic import BaseModel,ConfigDict,Field #xử lý request và response.
from decimal import Decimal
from typing import Optional


class DeparmentModel(BaseModel):
    id :  Optional[int] = None
    department_code : Optional[str] = None
    department_name : Optional[str] = None
    description : Optional[str] = None
    is_active : Optional[bool] = None

class DeparmentCreate(BaseModel):
    department_code: str = Field(..., min_length=1)
    department_name: str = Field(..., min_length=1)
    description: str
    is_active: Optional[bool] = None