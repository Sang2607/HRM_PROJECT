Generic single-database configuration.
để tạo import data sau khi create table
B1: alembic revision -m "create hrm tables and import excel" => Alembic sẽ tạo một file mới trong migrations -> versions
B2: Thêm chức năng đọc Excel:
thêm/sửa thư viện:

from typing import Sequence, Union
from pathlib import Path
import pandas as pd
from alembic import op
import sqlalchemy as sa