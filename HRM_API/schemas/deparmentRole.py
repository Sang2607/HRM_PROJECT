from pydantic import BaseModel,ConfigDict,Field #xử lý request và response.
from decimal import Decimal
from typing import Optional


class DeparmentRoleModel(BaseModel):
    id :  Optional[int] = None
    department_code :  Optional[str] = None
    role_name : Optional[str] = None
    description : Optional[str] = None
    status_id : Optional[int] = None

class DeparmentRoleCreateModel(BaseModel):
    department_code :  Optional[str] = None
    role_name: str = Field(..., min_length=1)
    description: str
    status_id: Optional[int] = None