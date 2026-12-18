from datatime import datetime
from pydantic import BaseModel, ConfigDict, Field
from decimal import Decimal

class TransactionCreate(BaseModel):
    type: TransactionType
    amount: Decimal = Field(gt=500,lt=5000,max_digits=6, decimal_places=2)
    reason: str|None

class TransactionRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    type: TransactionType
    amount: Decimal
    reason: str|None
    created_at: datatime