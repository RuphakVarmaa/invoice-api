# Database Connection Setup
# ==========================

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# ============================================
# DATABASE URL
# ============================================
# Format: postgresql://username:password@host:port/database
# On Mac with Homebrew, your username is your Mac username, no password needed

DATABASE_URL = "postgresql://localhost/invoice_db"

# ============================================
# ENGINE - The connection to database
# ============================================
# Think of it like opening a connection to PostgreSQL

engine = create_engine(DATABASE_URL)

# ============================================
# SESSION - How we talk to database
# ============================================
# Each request gets a session, like a conversation with the database

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# ============================================
# BASE - Parent class for all our models
# ============================================
# All database tables inherit from this

Base = declarative_base()


# ============================================
# HELPER - Get database session for each request
# ============================================

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
