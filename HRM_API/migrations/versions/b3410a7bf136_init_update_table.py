"""init update table

Revision ID: b3410a7bf136
Revises:
Create Date: 2026-08-17 08:55:51.935006
"""

from typing import Sequence, Union
from pathlib import Path
from datetime import datetime

import pandas as pd

from alembic import op
import sqlalchemy as sa


# =========================================================
# Revision identifiers
# =========================================================

revision: str = "b3410a7bf136"
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


# =========================================================
# Helper
# =========================================================

def parse_bool(value):
    """
    Chuyển dữ liệu Excel thành bool.

    Hỗ trợ:
    True / False
    1 / 0
    Yes / No
    Có / Không
    Hoạt động / Không hoạt động
    """

    if pd.isna(value):
        return None

    if isinstance(value, bool):
        return value

    if isinstance(value, (int, float)):
        return bool(value)

    value = str(value).strip().lower()

    if value in [
        "true",
        "1",
        "yes",
        "y",
        "có",
        "hoạt động",
        "active"
    ]:
        return True

    if value in [
        "false",
        "0",
        "no",
        "n",
        "không",
        "không hoạt động",
        "inactive"
    ]:
        return False

    return None


def parse_date(value):
    """
    Chuyển ngày từ Excel thành Python date.
    """

    if pd.isna(value):
        return None

    if isinstance(value, datetime):
        return value.date()

    try:
        return pd.to_datetime(value).date()
    except Exception:
        return None


# =========================================================
# Import Department
# =========================================================

def import_department():

    connection = op.get_bind()

    file_path = (
        Path(__file__).resolve().parents[2]
        / "dataFile"
        / "Department.xlsx"
    )

    if not file_path.exists():
        raise FileNotFoundError(
            f"Không tìm thấy file Excel: {file_path}"
        )

    df = pd.read_excel(file_path)

    for _, row in df.iterrows():

        department_code = (
            None
            if pd.isna(row["department_code"])
            else str(row["department_code"]).strip()
        )

        department_name = (
            None
            if pd.isna(row["department_name"])
            else str(row["department_name"]).strip()
        )

        connection.execute(
            sa.text("""
                INSERT INTO department
                (
                    department_code,
                    department_name,
                    description,
                    status_id,
                    is_active
                )
                VALUES
                (
                    :department_code,
                    :department_name,
                    :description,
                    :status_id,
                    :is_active
                )
            """),
            {
                "department_code": department_code,

                "department_name": department_name,

                "description": (
                    None
                    if pd.isna(row.get("description"))
                    else str(row["description"]).strip()
                ),

                "status_id": (
                    None
                    if pd.isna(row.get("status_id"))
                    else int(row["status_id"])
                ),

                "is_active": parse_bool(
                    row.get("is_active")
                )
            }
        )


# =========================================================
# Import Department Role
# =========================================================

def import_department_role():

    connection = op.get_bind()

    file_path = (
        Path(__file__).resolve().parents[2]
        / "dataFile"
        / "DepartmentRole.xlsx"
    )

    if not file_path.exists():
        raise FileNotFoundError(
            f"Không tìm thấy file Excel: {file_path}"
        )

    df = pd.read_excel(file_path)

    for _, row in df.iterrows():

        connection.execute(
            sa.text("""
                INSERT INTO department_role
                (
                    department_code,
                    role_name,
                    description,
                    status_id
                )
                VALUES
                (
                    :department_code,
                    :role_name,
                    :description,
                    :status_id
                )
            """),
            {
                "department_code": (
                    None
                    if pd.isna(row["department_code"])
                    else str(row["department_code"]).strip()
                ),

                "role_name": (
                    None
                    if pd.isna(row["role_name"])
                    else str(row["role_name"]).strip()
                ),

                "description": (
                    None
                    if pd.isna(row["description"])
                    else str(row["description"]).strip()
                ),

                "status_id": (
                    None
                    if pd.isna(row["status_id"])
                    else int(row["status_id"])
                )
            }
        )


# =========================================================
# Import Employee
# =========================================================

def import_employee():

    connection = op.get_bind()

    file_path = (
        Path(__file__).resolve().parents[2]
        / "dataFile"
        / "Employee.xlsx"
    )

    if not file_path.exists():
        raise FileNotFoundError(
            f"Không tìm thấy file Excel: {file_path}"
        )

    df = pd.read_excel(file_path)

    for _, row in df.iterrows():

        # =================================================
        # Department
        # Excel dùng department_code
        # =================================================


        if not pd.isna(row.get("department_code")):

            department_code = str(
                row["department_code"]
            ).strip()

            result = connection.execute(
                sa.text("""
                    SELECT id
                    FROM department
                    WHERE department_code = :department_code
                """),
                {
                    "department_code": department_code
                }
            )

            department = result.fetchone()

            if department is None:
                raise ValueError(
                    f"Không tìm thấy department_code "
                    f"'{department_code}' "
                    f"trong bảng department"
                )


        # =================================================
        # Role
        # Excel dùng role_name
        # DB dùng role_id
        # =================================================

        role_id = None

        if (
            not pd.isna(row.get("department_code"))
            and not pd.isna(row.get("role_name"))
        ):

            department_code = str(
                row["department_code"]
            ).strip()

            role_name = str(
                row["role_name"]
            ).strip()

            result = connection.execute(
                sa.text("""
                    SELECT id
                    FROM department_role
                    WHERE department_code = :department_code
                    AND role_name = :role_name
                """),
                {
                    "department_code": department_code,
                    "role_name": role_name
                }
            )

            role = result.fetchone()

            if role is None:
                raise ValueError(
                    f"Không tìm thấy role "
                    f"'{role_name}' "
                    f"của department "
                    f"'{department_code}'"
                )

            role_id = role[0]

        # =================================================
        # Insert Employee
        # =================================================

        connection.execute(
            sa.text("""
                INSERT INTO employee
                (
                    name,
                    email,
                    role_id,
                    gender,
                    date_of_birth,
                    hire_date,
                    termination_date,
                    salary,
                    status_id,
                    is_active,
                    experience_years,
                    education_level
                )
                VALUES
                (
                    :name,
                    :email,
                    :role_id,
                    :gender,
                    :date_of_birth,
                    :hire_date,
                    :termination_date,
                    :salary,
                    :status_id,
                    :is_active,
                    :experience_years,
                    :education_level
                )
            """),
            {
                # -----------------------------------------
                # Basic
                # -----------------------------------------

                "name": (
                    None
                    if pd.isna(row["name"])
                    else str(row["name"]).strip()
                ),

                "email": (
                    None
                    if pd.isna(row["email"])
                    else str(row["email"]).strip()
                ),

                # -----------------------------------------
                # Organization
                # -----------------------------------------

                "role_id": (
                    None
                    if pd.isna(row.get("role_id"))
                    else int(row["role_id"])
                ),
                # -----------------------------------------
                # Personal
                # -----------------------------------------

                "gender": (
                    None
                    if pd.isna(row.get("gender"))
                    else str(row["gender"]).strip()
                ),

                "date_of_birth": parse_date(
                    row.get("date_of_birth")
                ),

                # -----------------------------------------
                # Employment
                # -----------------------------------------

                "hire_date": parse_date(
                    row.get("hire_date")
                ),

                "termination_date": parse_date(
                    row.get("termination_date")
                ),

                # -----------------------------------------
                # Salary
                # -----------------------------------------

                "salary": (
                    None
                    if pd.isna(row.get("salary"))
                    else float(row["salary"])
                ),

                # -----------------------------------------
                # Status
                # -----------------------------------------

                "status_id": (
                    None
                    if pd.isna(row.get("status_id"))
                    else int(row["status_id"])
                ),

                "is_active": parse_bool(
                    row.get("is_active")
                ),

                # -----------------------------------------
                # Experience
                # -----------------------------------------

                "experience_years": (
                    None
                    if pd.isna(row.get("experience_years"))
                    else int(row["experience_years"])
                ),

                # -----------------------------------------
                # Education
                # -----------------------------------------

                "education_level": (
                    None
                    if pd.isna(row.get("education_level"))
                    else str(row["education_level"]).strip()
                )
            }
        )


# =========================================================
# UPGRADE
# =========================================================

def upgrade() -> None:

    # =====================================================
    # Department
    # =====================================================

    op.create_table(
        "department",

        sa.Column(
            "id",
            sa.Integer(),
            nullable=False
        ),

        sa.Column(
            "department_code",
            sa.String(length=50),
            nullable=False
        ),

        sa.Column(
            "department_name",
            sa.NVARCHAR(length=100),
            nullable=False
        ),

        sa.Column(
            "description",
            sa.NVARCHAR(length=500),
            nullable=True
        ),

        sa.Column(
            "status_id",
            sa.Integer(),
            nullable=True
        ),

        sa.Column(
            "is_active",
            sa.Boolean(),
            nullable=True
        ),

        sa.PrimaryKeyConstraint("id"),

        sa.UniqueConstraint(
            "department_code"
        ),

        sa.UniqueConstraint(
            "department_name"
        )
    )

    op.create_index(
        "ix_department_id",
        "department",
        ["id"],
        unique=False
    )


    # =====================================================
    # Department Role
    # =====================================================

    op.create_table(
        "department_role",

        sa.Column(
            "id",
            sa.Integer(),
            nullable=False
        ),

        sa.Column(
            "department_code",
            sa.String(length=50),
            nullable=True
        ),

        sa.Column(
            "role_name",
            sa.NVARCHAR(length=100),
            nullable=False
        ),

        sa.Column(
            "description",
            sa.NVARCHAR(length=500),
            nullable=True
        ),

        sa.Column(
            "status_id",
            sa.Integer(),
            nullable=True
        ),

        sa.PrimaryKeyConstraint("id")
    )

    op.create_index(
        "ix_department_role_id",
        "department_role",
        ["id"],
        unique=False
    )


    # =====================================================
    # Employee
    # =====================================================

    op.create_table(
        "employee",

        sa.Column(
            "id",
            sa.Integer(),
            nullable=False
        ),

        sa.Column(
            "name",
            sa.NVARCHAR(length=100),
            nullable=False
        ),

        sa.Column(
            "email",
            sa.String(length=100),
            nullable=True
        ),

        sa.Column(
            "role_id",
            sa.Integer(),
            nullable=True
        ),

        sa.Column(
            "gender",
            sa.NVARCHAR(length=20),
            nullable=True
        ),

        sa.Column(
            "date_of_birth",
            sa.Date(),
            nullable=True
        ),

        sa.Column(
            "hire_date",
            sa.Date(),
            nullable=True
        ),

        sa.Column(
            "termination_date",
            sa.Date(),
            nullable=True
        ),

        sa.Column(
            "salary",
            sa.Numeric(
                precision=18,
                scale=2
            ),
            nullable=True
        ),

        sa.Column(
            "status_id",
            sa.Integer(),
            nullable=True
        ),

        sa.Column(
            "is_active",
            sa.Boolean(),
            nullable=True
        ),

        sa.Column(
            "experience_years",
            sa.Integer(),
            nullable=True
        ),

        sa.Column(
            "education_level",
            sa.NVARCHAR(length=50),
            nullable=True
        ),

        sa.PrimaryKeyConstraint("id")
    )

    op.create_index(
        "ix_employee_id",
        "employee",
        ["id"],
        unique=False
    )


    # =====================================================
    # User
    # =====================================================

    op.create_table(
        "user",

        sa.Column(
            "id",
            sa.Integer(),
            nullable=False
        ),

        sa.Column(
            "username",
            sa.String(length=50),
            nullable=False
        ),

        sa.Column(
            "password_hash",
            sa.String(length=255),
            nullable=False
        ),

        sa.Column(
            "email",
            sa.String(length=100),
            nullable=True
        ),

        sa.Column(
            "employee_id",
            sa.Integer(),
            nullable=True
        ),

        sa.Column(
            "status_id",
            sa.Integer(),
            nullable=True
        ),

        sa.Column(
            "is_active",
            sa.Boolean(),
            nullable=True
        ),

        sa.PrimaryKeyConstraint("id")
    )

    op.create_index(
        "ix_user_id",
        "user",
        ["id"],
        unique=False
    )


    # =====================================================
    # IMPORT DATA
    # =====================================================

    # 1. Department trước
    import_department()

    # 2. Role sau Department
    import_department_role()

    # 3. Employee cuối cùng
    import_employee()


# =========================================================
# DOWNGRADE
# =========================================================

def downgrade() -> None:

    op.drop_index(
        "ix_user_id",
        table_name="user"
    )

    op.drop_table("user")

    op.drop_index(
        "ix_employee_id",
        table_name="employee"
    )

    op.drop_table("employee")

    op.drop_index(
        "ix_department_role_id",
        table_name="department_role"
    )

    op.drop_table("department_role")


    op.drop_table("department")