import sys
from pathlib import Path
PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.append(str(PROJECT_ROOT))
from Common.Constants.SystemConstants import SystemConstants
DATABASE_URL = SystemConstants.DATABASE_URL

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

#connection string SQL Server
DATABASE_URL = SystemConstants.DATABASE_URL

engine = create_engine(
    DATABASE_URL,
    pool_size=10,
    max_overflow=20,
    echo=True  # log SQL ra console (dev mode)
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)