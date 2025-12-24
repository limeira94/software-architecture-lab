from sqlalchemy.orm import Session
from app.repositories import repositories
from app.schemas import schemas
from app.models import models

class PaymentService:
    def __init__(self):
        self.repository = repositories.PaymentRepository()

    def create_payment(self, db: Session, payment: schemas.PaymentCreate):
        return self.repository.create_payment(db=db, payment=payment)

    def get_payments(self, db: Session, skip: int = 0, limit: int = 100):
        return self.repository.get_payments(db=db, skip=skip, limit=limit)

    def get_payment(self, db: Session, payment_id: int):
        return self.repository.get_payment(db=db, payment_id=payment_id)

    def update_payment_status(self, db: Session, payment_id: int, status: models.PaymentStatus):
        return self.repository.update_payment_status(db=db, payment_id=payment_id, status=status)
