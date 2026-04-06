from beanie import Document
from pydantic import BaseModel
from enum import Enum
from datetime import datetime
from bson import ObjectId
from typing import Optional

class RecordType(str, Enum):
    INCOME = "income"
    EXPENSE = "expense"

class FinancialRecord(Document):
    amount: float
    type: RecordType
    category: str
    date: datetime
    notes: Optional[str] = None
    created_by: str  # User ID as string

    class Settings:
        name = "financial_records"