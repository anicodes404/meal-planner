import os
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

#Load variables from backend 
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL: 
    raise ValueError("DATABASE_URL is not configured. ")

# Create the database engine
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
)

#Create Database sessions
SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False, 
    autocommit=False,

)

# Base class for database models
class Base(DeclarativeBase):
    pass