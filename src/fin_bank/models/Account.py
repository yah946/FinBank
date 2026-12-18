from typing import List
from enum import Enum
from sqlalchemy import Enum as SQLAlchemyEnum
from decimal import Decimal
from sqlalchemy import Numeric
from sqlalchemy import ForeignKey
from sqlalchemy import String
from sqlalchemy import DateTime
from datetime import datetime
from sqlalchemy import func
from sqlalchemy.orm import Mapped, mapped_column,relationship
from fin_bank.core.base import Base
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from fin_bank.models.User import User
    from fin_bank.models.Deposit import Deposit
    from fin_bank.models.Withdraw import Withdraw
    from fin_bank.models.Transfer import Transfer


class AccountType(Enum):
    CURRENT = "current"
    SAVING = "saving"

class AccountStatus(Enum):
    ACTIVE = "active"
    BLOCKED = "blocked"

class Account(Base):
    __tablename__ = 'accounts'

    def __repr__(self)->str:
        return f"Account(rib={self.rib!r}, client_id={self.client.id!r}, client={self.client.fullname!r}, balance={self.balance!r})"
    
    id: Mapped[int] = mapped_column(primary_key=True)
    rib: Mapped[str] = mapped_column(String(12),unique=True,nullable=False)
    balance: Mapped[Decimal] = mapped_column(Numeric(precision=12,scale=2),nullable=False,default=Decimal("0.00"))
    type: Mapped[AccountType] = mapped_column(SQLAlchemyEnum(AccountType),default=AccountType.CURRENT,nullable=False)
    status: Mapped[AccountStatus] = mapped_column(SQLAlchemyEnum(AccountStatus),default=AccountStatus.ACTIVE,nullable=False)
    client_id: Mapped[int] = mapped_column(ForeignKey('users.id',ondelete="CASCADE"),nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True),server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True),server_default=func.now(),onupdate=func.now())

    client: Mapped["User"] = relationship(back_populates="accounts")
    deposits: Mapped[list["Deposit"]] = relationship(back_populates="account")
    withdraws: Mapped[list["Withdraw"]] = relationship(back_populates="account")
    outgoing_transfers: Mapped[list["Transfer"]] = relationship(foreign_keys='Transfer.source_id',back_populates="source")
    incoming_transfers: Mapped[list["Transfer"]] = relationship(foreign_keys='Transfer.sink_id',back_populates="sink")