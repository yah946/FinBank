from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import TYPE_CHECKING
from fin_bank.core.base import Base

if TYPE_CHECKING:
    from fin_bank.models.Account import Account
    from fin_bank.models.Transaction import Transaction

class Transfer(Base):
    __tablename__ = 'transfers'

    id: Mapped[int] = mapped_column(primary_key=True)
    transaction_id: Mapped[int] = mapped_column(ForeignKey("transactions.id", ondelete="CASCADE"), unique=True,nullable=False)
    source_id: Mapped[int] = mapped_column(ForeignKey('accounts.id'), nullable=False)
    sink_id: Mapped[int] = mapped_column(ForeignKey('accounts.id'), nullable=False)

    transaction:Mapped["Transaction"] = relationship(back_populates='transfer')
    source: Mapped["Account"] = relationship(foreign_keys=[source_id],back_populates='outgoing_transfers')
    sink: Mapped["Account"] = relationship(foreign_keys=[sink_id],back_populates='incoming_transfers')