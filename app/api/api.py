from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app import schemas, services, models
from app.database.database import SessionLocal

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

payment_service = services.PaymentService()

@router.post("/payments/", response_model=schemas.Payment)
def create_payment(payment: schemas.PaymentCreate, db: Session = Depends(get_db)):
    return payment_service.create_payment(db=db, payment=payment)

@router.get("/payments/", response_model=List[schemas.Payment])
def read_payments(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    payments = payment_service.get_payments(db, skip=skip, limit=limit)
    return payments

@router.get("/payments/{payment_id}", response_model=schemas.Payment)
def read_payment(payment_id: int, db: Session = Depends(get_db)):
    db_payment = payment_service.get_payment(db, payment_id=payment_id)
    if db_payment is None:
        raise HTTPException(status_code=404, detail="Payment not found")
    return db_payment

@router.put("/payments/{payment_id}/status", response_model=schemas.Payment)
def update_payment_status(payment_id: int, status: models.PaymentStatus, db: Session = Depends(get_db)):
    db_payment = payment_service.update_payment_status(db, payment_id=payment_id, status=status)
    if db_payment is None:
        raise HTTPException(status_code=404, detail="Payment not found")
    return db_payment
