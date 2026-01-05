# finance-tracker-backend/models.py
from sqlalchemy import Column, Integer, String, Float, Date, ForeignKey, Enum
from sqlalchemy.orm import relationship
from .database import Base
from enum import Enum as PyEnum

# Define Enum for transaction types
class TransactionType(PyEnum):
    INCOME = "income"
    EXPENSE = "expense"

# Define Enum for account types
class AccountType(PyEnum):
    CHECKING = "checking"
    SAVINGS = "savings"
    CREDIT_CARD = "credit_card"
    LOAN = "loan"
    INVESTMENT = "investment"

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    # Simplified for direct access: removed unique=True from username and removed hashed_password
    username = Column(String, index=True, default="default_user")

    accounts = relationship("Account", back_populates="owner")
    categories = relationship("Category", back_populates="owner")
    transactions = relationship("Transaction", back_populates="owner")
    recurring_payments = relationship("RecurringPayment", back_populates="owner")
    locked_funds = relationship("LockedFunds", back_populates="owner")

class Account(Base):
    __tablename__ = "accounts"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    type = Column(Enum(AccountType), index=True)
    currency = Column(String, default="USD")
    starting_balance = Column(Float, default=0.0)
    user_id = Column(Integer, ForeignKey("users.id"))

    owner = relationship("User", back_populates="accounts")
    transactions = relationship("Transaction", back_populates="account")
    recurring_payments = relationship("RecurringPayment", back_populates="account")
    locked_funds = relationship("LockedFunds", back_populates="account")

class Category(Base):
    __tablename__ = "categories"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True) # Removed unique=True for simplicity
    user_id = Column(Integer, ForeignKey("users.id"))

    owner = relationship("User", back_populates="categories")
    transactions = relationship("Transaction", back_populates="category")

class Transaction(Base):
    __tablename__ = "transactions"

    id = Column(Integer, primary_key=True, index=True)
    account_id = Column(Integer, ForeignKey("accounts.id"))
    user_id = Column(Integer, ForeignKey("users.id"))
    date = Column(Date, index=True)
    description = Column(String, index=True)
    amount = Column(Float)
    type = Column(Enum(TransactionType), index=True)
    category_id = Column(Integer, ForeignKey("categories.id"), nullable=True) # Nullable for uncategorized

    account = relationship("Account", back_populates="transactions")
    owner = relationship("User", back_populates="transactions")
    category = relationship("Category", back_populates="transactions")

class RecurringPayment(Base):
    __tablename__ = "recurring_payments"

    id = Column(Integer, primary_key=True, index=True)
    account_id = Column(Integer, ForeignKey("accounts.id"))
    user_id = Column(Integer, ForeignKey("users.id"))
    description = Column(String, index=True)
    amount = Column(Float)
    frequency = Column(String, index=True) # e.g., "monthly", "yearly", "weekly", "daily"
    start_date = Column(Date, index=True)
    end_date = Column(Date, nullable=True) # Optional end date

    account = relationship("Account", back_populates="recurring_payments")
    owner = relationship("User", back_populates="recurring_payments")

class LockedFunds(Base):
    __tablename__ = "locked_funds"

    id = Column(Integer, primary_key=True, index=True)
    account_id = Column(Integer, ForeignKey("accounts.id"))
    user_id = Column(Integer, ForeignKey("users.id"))
    name = Column(String, index=True) # e.g., "Fixed Deposit", "Investment Fund"
    amount = Column(Float)
    purchase_date = Column(Date, index=True)
    maturity_date = Column(Date, nullable=True) # For term deposits, etc.
    expected_return_rate = Column(Float, nullable=True) # Annual percentage rate

    account = relationship("Account", back_populates="locked_funds")
    owner = relationship("User", back_populates="locked_funds")