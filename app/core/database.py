from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from typing import Generator

# NOTE: For security, it is highly recommended to use environment variables
# (like Python-dotenv or Pydantic Settings) to load these credentials.
# Replace these with your actual credentials!

# 1. DATABASE CONNECTION URL (using mysqlclient driver: mysql+mysqldb)
# Format: "mysql+driver://user:password@host:port/dbname"
# We will use the 'mysqlclient' driver (`mysqldb`):
# If you used mysql-connector-python, the format would be: "mysql+mysqlconnector://..."

SQLALCHEMY_DATABASE_URL = (
    "mysql+mysqlconnector://USER_NAME:PASSWORD@HOST_NAME:3306/DB_NAME"
)

# Replace placeholders with your real credentials:
# Example: "mysql+mysqldb://admin:mysecretpassword@localhost:3306/fastapidb"

# 2. CREATE THE ENGINE
# The engine is the source of database connectivity.
engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    pool_pre_ping=True # Optional: tests connection before use
)

# 3. CREATE A SESSION FACTORY
# SessionLocal is a factory that produces Session objects. Each instance
# of SessionLocal will be a database session.
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# 4. DECLARATIVE BASE
# Base is the base class that your SQLAlchemy models (like User) will inherit from.
Base = declarative_base()

# --- Dependency Function for Routers ---
def get_db() -> Generator:
    """
    Dependency function to get a DB session.
    It will be used in the FastAPI `Depends` injection.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()