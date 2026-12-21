from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field
from decimal import Decimal

from fin_bank.models.Account import AccountType, AccountStatus

class AccountCreate(BaseModel):
    type: AccountType
    client_id: int = Field(gt=0)

class AccountUpdate(BaseModel):
    status: AccountStatus

class AccountResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    rib: str 
    balance: Decimal
    type: AccountType 
    status: AccountStatus 
    client_id: int 
    created_at: datetime 
    updated_at: datetime