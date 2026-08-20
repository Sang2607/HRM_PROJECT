from pathlib import Path
import subprocess
import sys
import pyodbc
from Common.Constants.SystemConstants import SystemConstants

PROJECT_ROOT = Path(__file__).resolve().parent

API_PATH = PROJECT_ROOT / "HRM_API"

DATABASE_NAME = SystemConstants.DB_NAME

# ============================================================
# 1. KIỂM TRA DATABASE
# ============================================================
DATABASE_CONNECTION_STRING = SystemConstants.ODBC_CONNECTION_STRING
def check_database():
    print()
    print("=" * 70)
    print("1. KIỂM TRA DATABASE")
    print("=" * 70)
    print()

    connection = None

    try:
        try:
            connection = pyodbc.connect(
                DATABASE_CONNECTION_STRING
            )

            connection.autocommit = True

            print("Kết nối SQL Server thành công.")

        except pyodbc.Error as e:

            error_message = str(e)

            print("Không thể kết nối SQL Server.")
            print()
            print(error_message)
          
            if (
                "Cannot open database" in error_message
                and DATABASE_NAME in error_message
            ):
                print()
                print(f"Database '{DATABASE_NAME}' chưa tồn tại.")
                print("Đang kết nối vào database master...")
                master_connection_string = (
                    DATABASE_CONNECTION_STRING
                    .replace(
                        f"DATABASE={DATABASE_NAME}",
                        "DATABASE=master"
                    )
                    .replace(
                        f"database={DATABASE_NAME}",
                        "database=master"
                    )
                )

                try:
                    connection = pyodbc.connect(
                        master_connection_string
                    )

                    connection.autocommit = True

                    print("Kết nối database master thành công.")

                except Exception as master_error:
                    print()
                    print("Không thể kết nối database master.")
                    print(master_error)

                    sys.exit(1)
            else:
                print()
                print("Lỗi kết nối SQL Server không phải do thiếu database.")

                sys.exit(1)

        cursor = connection.cursor()

        result = cursor.execute(
            """
            SELECT name
            FROM sys.databases
            WHERE name = ?
            """,
            DATABASE_NAME
        ).fetchone()

        if result:

            print()
            print(
                f"Database '{DATABASE_NAME}' đã tồn tại."
            )
        else:

            print()
            print(
                f"Database '{DATABASE_NAME}' chưa tồn tại."
            )

            print(
                f"Đang tạo database '{DATABASE_NAME}'..."
            )

            try:

                cursor.execute(
                    f"CREATE DATABASE [{DATABASE_NAME}]"
                )

                print(
                    f"Đã tạo database '{DATABASE_NAME}'."
                )

            except Exception as e:

                print()
                print("Không thể tạo database.")
                print()
                print(e)

                cursor.close()
                connection.close()

                sys.exit(1)

        cursor.close()
        connection.close()

        print()
        print("Kiểm tra database hoàn tất.")

    except Exception as e:

        print()
        print("=" * 70)
        print("LỖI KHÔNG XÁC ĐỊNH")
        print("=" * 70)
        print()
        print(e)

        if connection:
            connection.close()

        sys.exit(1)


# ============================================================
# 2. CHẠY ALEMBIC
# ============================================================

def run_alembic():

    print()
    print("=" * 70)
    print("2. CHẠY ALEMBIC")
    print("=" * 70)

    print()
    print(f"API path: {API_PATH}")
    print()

    if not API_PATH.exists():

        print(
            f"Không tìm thấy thư mục HRM_API: {API_PATH}"
        )

        sys.exit(1)

    alembic_ini = API_PATH / "alembic.ini"

    if not alembic_ini.exists():

        print(
            f"Không tìm thấy alembic.ini: {alembic_ini}"
        )

        sys.exit(1)

    print("Đang chạy:")
    print("alembic upgrade head")
    print()

    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "alembic",
            "upgrade",
            "head"
        ],
        cwd=API_PATH,
        check=False
    )

    if result.returncode != 0:

        print()
        print("=" * 70)
        print("ALEMBIC THẤT BẠI")
        print("=" * 70)

        sys.exit(result.returncode)

    print()
    print("Alembic chạy thành công.")


# ============================================================
# 3. KIỂM TRA KẾT QUẢ
# ============================================================

def check_tables():

    print()
    print("=" * 70)
    print("3. KIỂM TRA BẢNG")
    print("=" * 70)

    try:

        connection = pyodbc.connect(DATABASE_CONNECTION_STRING)

        cursor = connection.cursor()

        tables = cursor.execute(
            """
            SELECT name
            FROM sys.tables
            ORDER BY name
            """
        ).fetchall()

        if not tables:

            print("Không tìm thấy bảng.")

        else:

            print("Các bảng hiện có:")

            for table in tables:

                print(f"  - {table[0]}")

        cursor.close()
        connection.close()

    except Exception as e:

        print("Không thể kiểm tra bảng.")
        print(e)


# ============================================================
# MAIN
# ============================================================

def main():

    print()
    print("=" * 70)
    print("HRM PROJECT SETUP")
    print("=" * 70)

    print()
    print(f"Project: {PROJECT_ROOT}")

    # 1. Tạo database nếu chưa có
    check_database()

    # 2. Chạy migration + import Excel
    run_alembic()

    # 3. Kiểm tra bảng
    check_tables()

    print()
    print("=" * 70)
    print("SETUP HOÀN TẤT")
    print("=" * 70)

    print()
    print("Database:")
    print(f"  {DATABASE_NAME}")

    print()
    print("Project đã được khởi tạo thành công.")


if __name__ == "__main__":
    main()