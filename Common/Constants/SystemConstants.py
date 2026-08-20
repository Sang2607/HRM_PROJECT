class SystemConstants:

    DB_DRIVER = "ODBC Driver 17 for SQL Server"

    DB_SERVER = r"(localdb)\MSSQLLocalDB"

    DB_NAME = "HRM"

    DB_TRUSTED_CONNECTION = "yes"
    # Dùng cho pyodbc
    ODBC_CONNECTION_STRING = (
        f"DRIVER={{{DB_DRIVER}}};"
        f"SERVER={DB_SERVER};"
        f"DATABASE={DB_NAME};"
        "Trusted_Connection=yes;"
    )
    # Dùng cho SQLAlchemy
    DATABASE_URL = (
        "mssql+pyodbc:///?odbc_connect="
        f"DRIVER={{{DB_DRIVER}}};"
        f"SERVER={DB_SERVER};"
        f"DATABASE={DB_NAME};"
        f"Trusted_Connection={DB_TRUSTED_CONNECTION};"
    )

    API_HOST = "localhost"
    API_PORT = 8000

    WEB_HOST = "localhost"
    WEB_PORT = 5000