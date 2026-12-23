from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field
from typing import Annotated, Literal, Union
from decimal import Decimal
from fin_bank.models.Transaction import TransactionType

class TransactionBase(BaseModel):
    amount: Decimal = Field(gt=500,lt=5000,max_digits=6, decimal_places=2)
    reason: str|None = Field(default=None, max_length=255)

class DepositTransactionCreate(TransactionBase):
    type: Literal[TransactionType.DEPOSIT]
    account_id: int = Field(gt=0)

class WithdrawTransactionCreate(TransactionBase):
    type: Literal[TransactionType.WITHDRAW]
    account_id: int = Field(gt=0)

class TransferTransactionCreate(TransactionBase):
    type: Literal[TransactionType.TRANSFER]
    source_id: int = Field(gt=0)
    sink_id: int = Field(gt=0)

TransactionCreate = Annotated[
    Union[
        DepositTransactionCreate,
        WithdrawTransactionCreate,
        TransferTransactionCreate
    ],
    Field(discriminator="type")
]

class DepositResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    account_id: int


class WithdrawResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    account_id: int


class TransferResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    source_id: int
    sink_id: int

class TransactionResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    type: TransactionType
    amount: Decimal
    reason: str|None
    created_at: datetime

    deposit: DepositResponse | None = None
    withdraw: WithdrawResponse | None = None
    transfer: TransferResponse | None = None