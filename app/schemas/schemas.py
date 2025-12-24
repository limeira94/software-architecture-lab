from pydantic import BaseModel
from app.models.models import PaymentStatus

class PaymentBase(BaseModel):
    amount: float
    currency: str

class PaymentCreate(PaymentBase):
    pass

class Payment(PaymentBase):
    id: int
    status: PaymentStatus

    class Config:
        from_attributes = True
