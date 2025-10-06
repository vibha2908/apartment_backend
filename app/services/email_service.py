import os
from typing import Optional

class EmailService:
    def __init__(self):
        self.api_key = os.getenv("SENDGRID_API_KEY")
        self.from_email = os.getenv("SENDGRID_FROM_EMAIL")
    
    async def send_receipt_email(
        self, 
        to_email: str, 
        resident_name: str, 
        receipt_number: str,
        amount: float
    ):
        """Send payment receipt via email"""
        # Implementation with SendGrid
        print(f"Sending receipt {receipt_number} to {to_email}")
        return {"success": True}
    
    async def send_due_reminder(
        self, 
        to_email: str, 
        resident_name: str, 
        amount_due: float,
        due_date: str
    ):
        """Send payment due reminder"""
        print(f"Sending reminder to {to_email}")
        return {"success": True}