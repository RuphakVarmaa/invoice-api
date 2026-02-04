# Database Models (Tables)
# =========================

from sqlalchemy import Column, Integer, String, Float, Boolean, DateTime
from sqlalchemy.sql import func
from database import Base

# ============================================
# INVOICE MODEL
# ============================================
# This Python class = PostgreSQL table
#
# Compare to SQL:
# CREATE TABLE invoices (
#     id SERIAL PRIMARY KEY,
#     customer VARCHAR NOT NULL,
#     amount FLOAT NOT NULL,
#     paid BOOLEAN DEFAULT FALSE,
#     created_at TIMESTAMP DEFAULT NOW()
# );

class Invoice(Base):
    __tablename__ = "invoices"  # Table name in PostgreSQL

    id = Column(Integer, primary_key=True, index=True)
    customer = Column(String, nullable=False)
    amount = Column(Float, nullable=False)
    paid = Column(Boolean, default=False)
    created_at = Column(DateTime, server_default=func.now())


# ============================================
# EXPLANATION
# ============================================
#
# Column(Integer)      → INT in SQL
# Column(String)       → VARCHAR in SQL
# Column(Float)        → FLOAT in SQL
# Column(Boolean)      → BOOLEAN in SQL
# primary_key=True     → This is the ID
# nullable=False       → NOT NULL in SQL
# default=False        → Default value
# server_default=func.now() → Database sets timestamp
#
# ============================================
