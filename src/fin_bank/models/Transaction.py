from enum import Enum
from sqlalchemy import Enum as SQLAlchemyEnum
from decimal import Decimal
from sqlalchemy import Numeric
from sqlalchemy import String
from sqlalchemy import DateTime
from datetime import datetime
from sqlalchemy import func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import TYPE_CHECKING
from fin_bank.core.base import Base

if TYPE_CHECKING:
    from fin_bank.models.Deposit import Deposit
    from fin_bank.models.Withdraw import Withdraw
    from fin_bank.models.Transfer import Transfer

class TransactionType(Enum):
    DEPOSIT = "deposit"
    WITHDRAW = "withdraw"
    TRANSFER = "transfer"

class Transaction(Base):
    __tablename__ = 'transactions'

    def __repr__(self)->str:
        return f"Transaction(type={self.type!r}, amount={self.amount!r})"
    
    id: Mapped[int] = mapped_column(primary_key=True)
    type: Mapped[TransactionType] = mapped_column(SQLAlchemyEnum(TransactionType), nullable=False)
    amount: Mapped[Decimal] = mapped_column(Numeric(precision=6,scale=2))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True),server_default=func.now())
    reason: Mapped[str|None] = mapped_column(String(255),nullable=True)
    
    deposit:Mapped["Deposit | None"] = relationship(back_populates='transaction',uselist=False, cascade="all, delete-orphan")
    withdraw:Mapped["Withdraw | None"] = relationship(back_populates='transaction',uselist=False, cascade="all, delete-orphan")
    transfer:Mapped["Transfer | None"] = relationship(back_populates='transaction',uselist=False, cascade="all, delete-orphan")