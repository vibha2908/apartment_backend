from pydantic import BaseModel, EmailStr
from datetime import date, datetime
from typing import Optional
from decimal import Decimal

class ResidentBase(BaseModel):
    flat_no: str
    name: str
    phone: Optional[str] = None
    email: Optional[str] = None
    alternate_contact: Optional[str] = None
    emergency_contact_name: Optional[str] = None
    emergency_contact_phone: Optional[str] = None
    move_in_date: Optional[date] = None
    is_owner: bool = True
    is_active: bool = True
    monthly_maintenance_amount: Decimal = 0.00

class ResidentCreate(ResidentBase):
    pass

class ResidentUpdate(BaseModel):
    flat_no: Optional[str] = None
    name: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[str] = None
    is_active: Optional[bool] = None
    monthly_maintenance_amount: Optional[Decimal] = None

class Resident(ResidentBase):
    resident_id: str
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

class PaymentCategoryBase(BaseModel):
    category_name: str
    description: Optional[str] = None
    is_recurring: bool = False
    default_amount: Optional[Decimal] = None

class PaymentCategoryCreate(PaymentCategoryBase):
    pass

class PaymentCategory(PaymentCategoryBase):
    category_id: str
    created_at: datetime
    
    class Config:
        from_attributes = True

class PaymentBase(BaseModel):
    resident_id: str
    category_id: str
    amount: Decimal
    payment_date: date
    due_date: Optional[date] = None
    payment_mode: str
    transaction_reference: Optional[str] = None
    late_fee: Decimal = 0.00
    discount: Decimal = 0.00
    notes: Optional[str] = None
    collected_by: Optional[str] = None

class PaymentCreate(PaymentBase):
    pass

class Payment(PaymentBase):
    payment_id: str
    payment_status: str
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

class ExpenseBase(BaseModel):
    category_id: str
    description: str
    vendor_name: Optional[str] = None
    vendor_contact: Optional[str] = None
    amount: Decimal
    expense_date: date
    payment_method: Optional[str] = None
    bill_number: Optional[str] = None
    notes: Optional[str] = None

class ExpenseCreate(ExpenseBase):
    pass

class Expense(ExpenseBase):
    expense_id: str
    approval_status: str
    approved_by: Optional[str] = None
    approval_date: Optional[date] = None
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True