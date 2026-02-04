# Invoice API - Connected to PostgreSQL
# ======================================

from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session

from database import engine, get_db, Base
from models import Invoice
from schemas import InvoiceCreate, InvoiceUpdate, InvoiceResponse

# ============================================
# CREATE TABLES
# ============================================
# This creates the invoices table in PostgreSQL if it doesn't exist

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Invoice API", version="2.0")

# ============================================
# CORS - Allow browser to call API
# ============================================
# Without this, browser blocks requests from HTML file

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins (for development)
    allow_methods=["*"],  # Allow all HTTP methods
    allow_headers=["*"],  # Allow all headers
)


# ============================================
# GET ALL INVOICES
# ============================================
# SQL equivalent: SELECT * FROM invoices

@app.get("/invoices", response_model=list[InvoiceResponse])
def get_all_invoices(db: Session = Depends(get_db)):
    invoices = db.query(Invoice).all()
    return invoices


# ============================================
# GET ONE INVOICE
# ============================================
# SQL equivalent: SELECT * FROM invoices WHERE id = ?

@app.get("/invoices/{invoice_id}", response_model=InvoiceResponse)
def get_invoice(invoice_id: int, db: Session = Depends(get_db)):
    invoice = db.query(Invoice).filter(Invoice.id == invoice_id).first()

    if not invoice:
        raise HTTPException(status_code=404, detail="Invoice not found")

    return invoice


# ============================================
# CREATE INVOICE
# ============================================
# SQL equivalent: INSERT INTO invoices (customer, amount, paid) VALUES (?, ?, ?)

@app.post("/invoices", response_model=InvoiceResponse)
def create_invoice(invoice_data: InvoiceCreate, db: Session = Depends(get_db)):
    # Create new Invoice object
    new_invoice = Invoice(
        customer=invoice_data.customer,
        amount=invoice_data.amount,
        paid=invoice_data.paid
    )

    # Add to database
    db.add(new_invoice)
    db.commit()
    db.refresh(new_invoice)  # Get the generated ID

    return new_invoice


# ============================================
# UPDATE INVOICE
# ============================================
# SQL equivalent: UPDATE invoices SET ... WHERE id = ?

@app.put("/invoices/{invoice_id}", response_model=InvoiceResponse)
def update_invoice(invoice_id: int, updates: InvoiceUpdate, db: Session = Depends(get_db)):
    invoice = db.query(Invoice).filter(Invoice.id == invoice_id).first()

    if not invoice:
        raise HTTPException(status_code=404, detail="Invoice not found")

    # Update only provided fields
    if updates.customer is not None:
        invoice.customer = updates.customer
    if updates.amount is not None:
        invoice.amount = updates.amount
    if updates.paid is not None:
        invoice.paid = updates.paid

    db.commit()
    db.refresh(invoice)

    return invoice


# ============================================
# DELETE INVOICE
# ============================================
# SQL equivalent: DELETE FROM invoices WHERE id = ?

@app.delete("/invoices/{invoice_id}")
def delete_invoice(invoice_id: int, db: Session = Depends(get_db)):
    invoice = db.query(Invoice).filter(Invoice.id == invoice_id).first()

    if not invoice:
        raise HTTPException(status_code=404, detail="Invoice not found")

    db.delete(invoice)
    db.commit()

    return {"message": "Invoice deleted", "id": invoice_id}


# ============================================
# PROJECT STRUCTURE NOW:
# ============================================
#
# claude testproj/
# ├── main.py      ← API endpoints (this file)
# ├── database.py  ← Database connection
# ├── models.py    ← Database tables
# └── schemas.py   ← Request/Response shapes
#
# ============================================
#
# FLOW:
# 1. Request comes in (JSON)
# 2. Pydantic schema validates it
# 3. SQLAlchemy model talks to PostgreSQL
# 4. Response schema formats the output
# 5. JSON sent back to client
#
# ============================================
