from sqlalchemy import Column, String, Boolean, DECIMAL, DateTime, ForeignKey, Text, Date, Integer
from sqlalchemy.dialects.mysql import CHAR
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base
import uuid

class Resident(Base):
    __tablename__ = "residents"
    
    resident_id = Column(CHAR(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    flat_no = Column(String(10), nullable=False, unique=True, index=True)
    name = Column(String(100), nullable=False)
    phone = Column(String(15), nullable=True)
    email = Column(String(100), nullable=True)
    alternate_contact = Column(String(15), nullable=True)
    emergency_contact_name = Column(String(100), nullable=True)
    emergency_contact_phone = Column(String(15), nullable=True)
    move_in_date = Column(Date, nullable=True)
    is_owner = Column(Boolean, default=True)
    is_active = Column(Boolean, default=True, index=True)
    monthly_maintenance_amount = Column(DECIMAL(10,2), default=0.00)
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())
    
    payments = relationship("Payment", back_populates="resident")
    due_reminders = relationship("DueReminder", back_populates="resident")

class PaymentCategory(Base):
    __tablename__ = "payment_categories"
    
    category_id = Column(CHAR(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    category_name = Column(String(50), nullable=False, unique=True)
    description = Column(Text, nullable=True)
    is_recurring = Column(Boolean, default=False)
    default_amount = Column(DECIMAL(10,2), nullable=True)
    created_at = Column(DateTime, server_default=func.now())
    
    payments = relationship("Payment", back_populates="category")
    due_reminders = relationship("DueReminder", back_populates="category")

class Payment(Base):
    __tablename__ = "payments"
    
    payment_id = Column(CHAR(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    resident_id = Column(CHAR(36), ForeignKey("residents.resident_id"), nullable=False)
    category_id = Column(CHAR(36), ForeignKey("payment_categories.category_id"), nullable=False)
    amount = Column(DECIMAL(10,2), nullable=False)
    payment_date = Column(Date, nullable=False)
    due_date = Column(Date, nullable=True)
    payment_mode = Column(String(20), nullable=False)
    transaction_reference = Column(String(100), nullable=True)
    late_fee = Column(DECIMAL(10,2), default=0.00)
    discount = Column(DECIMAL(10,2), default=0.00)
    payment_status = Column(String(20), default="Completed")
    notes = Column(Text, nullable=True)
    collected_by = Column(String(100), nullable=True)
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())
    
    resident = relationship("Resident", back_populates="payments")
    category = relationship("PaymentCategory", back_populates="payments")
    receipt = relationship("Receipt", back_populates="payment", uselist=False)

class Receipt(Base):
    __tablename__ = "receipts"
    
    receipt_id = Column(CHAR(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    receipt_number = Column(String(20), nullable=False, unique=True)
    payment_id = Column(CHAR(36), ForeignKey("payments.payment_id"), nullable=False)
    file_path = Column(String(500), nullable=True)
    file_size = Column(Integer, nullable=True)
    file_type = Column(String(10), default="PDF")
    issued_date = Column(Date, nullable=False)
    email_sent = Column(Boolean, default=False)
    email_sent_date = Column(DateTime, nullable=True)
    created_at = Column(DateTime, server_default=func.now())
    
    payment = relationship("Payment", back_populates="receipt")

class ExpenseCategory(Base):
    __tablename__ = "expense_categories"
    
    category_id = Column(CHAR(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    category_name = Column(String(50), nullable=False, unique=True)
    description = Column(Text, nullable=True)
    budget_limit = Column(DECIMAL(10,2), nullable=True)
    created_at = Column(DateTime, server_default=func.now())
    
    expenses = relationship("Expense", back_populates="category")

class Expense(Base):
    __tablename__ = "expenses"
    
    expense_id = Column(CHAR(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    category_id = Column(CHAR(36), ForeignKey("expense_categories.category_id"), nullable=False)
    description = Column(Text, nullable=False)
    vendor_name = Column(String(100), nullable=True)
    vendor_contact = Column(String(15), nullable=True)
    amount = Column(DECIMAL(10,2), nullable=False)
    expense_date = Column(Date, nullable=False)
    payment_method = Column(String(20), nullable=True)
    bill_number = Column(String(50), nullable=True)
    approval_status = Column(String(20), default="Pending")
    approved_by = Column(String(100), nullable=True)
    approval_date = Column(Date, nullable=True)
    receipt_path = Column(String(500), nullable=True)
    notes = Column(Text, nullable=True)
    created_by = Column(String(100), nullable=True)
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())
    
    category = relationship("ExpenseCategory", back_populates="expenses")

class DueReminder(Base):
    __tablename__ = "due_reminders"
    
    reminder_id = Column(CHAR(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    resident_id = Column(CHAR(36), ForeignKey("residents.resident_id"), nullable=False)
    category_id = Column(CHAR(36), ForeignKey("payment_categories.category_id"), nullable=False)
    due_date = Column(Date, nullable=False)
    amount_due = Column(DECIMAL(10,2), nullable=False)
    reminder_sent = Column(Boolean, default=False)
    reminder_sent_date = Column(DateTime, nullable=True)
    reminder_count = Column(Integer, default=0)
    status = Column(String(20), default="Active")
    created_at = Column(DateTime, server_default=func.now())
    
    resident = relationship("Resident", back_populates="due_reminders")
    category = relationship("PaymentCategory", back_populates="due_reminders")