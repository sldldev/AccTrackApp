# finance-tracker-backend/main.py
from fastapi import FastAPI
from .database import engine, Base, SessionLocal, create_tables # Import create_tables and SessionLocal
from .models import User, Account, Category, Transaction, RecurringPayment, LockedFunds # Import all models
import os
from dotenv import load_dotenv
import pandas as pd

# Load environment variables from .env file
load_dotenv()

# Create database tables if they don't exist
print("Creating database tables...")
create_tables() # Call the function to create tables
print("Database tables created or already exist.")

# --- Ensure a default user exists for direct access ---
# This ensures there's always a user to associate data with, even without login.
db = SessionLocal()
try:
    # Check if a user with ID 1 exists
    default_user = db.query(User).filter(User.id == 1).first()
    if not default_user:
        print("Creating default user with ID 1...")
        # Create a User instance. No password needed for direct access.
        default_user = User(id=1, username="default_user")
        db.add(default_user)
        db.commit()
        db.refresh(default_user)
        print(f"Default user '{default_user.username}' created with ID {default_user.id}.")
    else:
        print(f"Default user '{default_user.username}' (ID: {default_user.id}) already exists.")
finally:
    db.close()
# --- End default user creation ---


app = FastAPI()

@app.get("/")
async def read_root():
    return {"message": "Welcome to the Finance Tracker Backend!"}

# Example of how to run the app using uvicorn:
# Open your terminal in the 'finance-tracker-backend' directory and run:
# uvicorn main:app --reload