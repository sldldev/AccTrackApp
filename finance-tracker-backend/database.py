# finance-tracker-backend/database.py
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os

# Use the DATABASE_URL from the environment, default to a local SQLite file
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./finance_tracker.db")

# Create the SQLAlchemy engine
# For SQLite, connect_args={"check_same_thread": False} is often required
# as SQLite databases are not designed for concurrent writes from multiple threads.
engine = create_engine(
    DATABASE_URL, connect_args={"check_same_thread": False}
)

# Create a configured "SessionLocal" class
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Create a Base class for declarative models
Base = declarative_base()

# Function to create tables (will be called from main.py for initial setup)
def create_tables():
    Base.metadata.create_all(bind=engine)