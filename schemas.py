# Pydantic Schemas (Request/Response shapes)
# ==========================================

from pydantic import BaseModel
from typing import Optional
from datetime import datetime

# ============================================
# WHY SCHEMAS?
# ============================================
# Models = Database tables (SQLAlchemy)
# Schemas = API request/response shapes (Pydantic)
#
# They look similar but serve different purposes


# ============================================
# CREATE - What client sends to create invoice
# ============================================

class InvoiceCreate(BaseModel):
    customer: str
    amount: float
    paid: bool = False


# ============================================
# UPDATE - What client sends to update (all optional)
# ============================================

class InvoiceUpdate(BaseModel):
    customer: Optional[str] = None
    amount: Optional[float] = None
    paid: Optional[bool] = None


# ============================================
# RESPONSE - What we send back to client
# ============================================

class InvoiceResponse(BaseModel):
    id: int
    customer: str
    amount: float
    paid: bool
    created_at: datetime

    class Config:
        from_attributes = True  # Allows converting from SQLAlchemy model
