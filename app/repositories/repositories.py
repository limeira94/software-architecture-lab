from sqlalchemy.orm import Session
from app.models import models
from app.schemas import schemas

class PaymentRepository:
    def get_payment(self, db: Session, payment_id: int):
        return db.query(models.Payment).filter(models.Payment.id == payment_id).first()

    def get_payments(self, db: Session, skip: int = 0, limit: int = 100):
        return db.query(models.Payment).offset(skip).limit(limit).all()

    def create_payment(self, db: Session, payment: schemas.PaymentCreate):
        db_payment = models.Payment(**payment.model_dump())
        db.add(db_payment)
        db.commit()
        db.refresh(db_payment)
        return db_payment

    def update_payment_status(self, db: Session, payment_id: int, status: models.PaymentStatus):
        db_payment = self.get_payment(db, payment_id)
        if db_payment:
            db_payment.status = status
            db.commit()
            db.refresh(db_payment)
        return db_payment
