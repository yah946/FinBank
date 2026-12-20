from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field
from decimal import Decimal

class AccountCreate(BaseModel):
    balance: Decimal = Field(default=0)
    type: AccountType
    status: AccountStatus
    client_id: int = Field(gt=0)

class AccountUpdate(BaseModel):
    status: AccountStatus

class AccountRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    rib: str 
    balance: Decimal
    type: AccountType 
    status: AccountStatus 
    client_id: int 
    created_at: datetime 
    updated_at: datetime