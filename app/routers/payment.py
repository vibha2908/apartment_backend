from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app import models, database
from pydantic import BaseModel
from datetime import date

router = APIRouter(prefix="/payments", tags=["Payments"])

# ✅ Pydantic schema
class PaymentBase(BaseModel):
    amount: float
    date: date
    resident_id: int

class PaymentCreate(PaymentBase):
    pass

class PaymentResponse(PaymentBase):
    id: int

    class Config:
        from_attributes = True  # For Pydantic v2

# ✅ Create Payment
@router.post("/", response_model=PaymentResponse)
def create_payment(payment: PaymentCreate, db: Session = Depends(database.get_db)):
    db_payment = models.Payment(**payment.dict())
    db.add(db_payment)
    db.commit()
    db.refresh(db_payment)
    return db_payment

# ✅ Get all Payments
@router.get("/", response_model=list[PaymentResponse])
def get_payments(db: Session = Depends(database.get_db)):
    return db.query(models.Payment).all()

# ✅ Get one Payment
@router.get("/{payment_id}", response_model=PaymentResponse)
def get_payment(payment_id: int, db: Session = Depends(database.get_db)):
    payment = db.query(models.Payment).filter(models.Payment.id == payment_id).first()
    if not payment:
        raise HTTPException(status_code=404, detail="Payment not found")
    return payment

# ✅ Update Payment
@router.put("/{payment_id}", response_model=PaymentResponse)
def update_payment(payment_id: int, updated: PaymentCreate, db: Session = Depends(database.get_db)):
    payment = db.query(models.Payment).filter(models.Payment.id == payment_id).first()
    if not payment:
        raise HTTPException(status_code=404, detail="Payment not found")
    for key, value in updated.dict().items():
        setattr(payment, key, value)
    db.commit()
    db.refresh(payment)
    return payment

# ✅ Delete Payment
@router.delete("/{payment_id}")
def delete_payment(payment_id: int, db: Session = Depends(database.get_db)):
    payment = db.query(models.Payment).filter(models.Payment.id == payment_id).first()
    if not payment:
        raise HTTPException(status_code=404, detail="Payment not found")
    db.delete(payment)
    db.commit()
    return {"message": "Payment deleted successfully"}
