from typing import List
from typing import Optional
from enum import Enum
from sqlalchemy import Enum as SQLAlchemyEnum
from decimal import Decimal
from sqlalchemy import Numeric
from sqlalchemy import ForeignKey
from sqlalchemy import String
from sqlalchemy import DateTime
from datetime import datetime
from sqlalchemy import func
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.orm import relationship
from typing import TYPE_CHECKING
from fin_bank.core.base import Base

if TYPE_CHECKING:
    from fin_bank.models.Transaction import Transaction
    from fin_bank.models.Account import Account

class Withdraw(Base):
    __tablename__ = 'withdraws'

    id: Mapped[int] = mapped_column(primary_key=True)
    transaction_id: Mapped[int] = mapped_column(ForeignKey("transactions.id", ondelete="CASCADE"), unique=True,nullable=False)
    account_id: Mapped[int] = mapped_column(ForeignKey('accounts.id'),nullable=False)

    transaction:Mapped["Transaction"] = relationship(back_populates='withdraw')
    account: Mapped["Account"] = relationship(back_populates='withdraws')