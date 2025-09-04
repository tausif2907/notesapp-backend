import os
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from fastapi_utils.guid_type import setup_guids_postgresql

# Prefer a single DATABASE_URL if provided, else fall back to discrete vars
DATABASE_URL = os.getenv("DATABASE_URL")
if not DATABASE_URL:
    POSTGRES_HOSTNAME = os.getenv("POSTGRES_HOSTNAME", "127.0.0.1")
    POSTGRES_USER = os.getenv("POSTGRES_USER", "postgres")
    POSTGRES_PASSWORD = os.getenv("POSTGRES_PASSWORD", "password")
    POSTGRES_DB = os.getenv("POSTGRES_DB", "fastapi")
    DATABASE_PORT = os.getenv("DATABASE_PORT", "5432")

    # psycopg2-binary is in requirements; use the 'postgresql' dialect
    DATABASE_URL = (
        f"postgresql://{POSTGRES_USER}:{POSTGRES_PASSWORD}@"
        f"{POSTGRES_HOSTNAME}:{DATABASE_PORT}/{POSTGRES_DB}"
    )

engine = create_engine(DATABASE_URL, echo=False, pool_pre_ping=True)
setup_guids_postgresql(engine)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
