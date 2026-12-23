from typing import List
from sqlalchemy import ForeignKey
from sqlalchemy import DateTime
from datetime import datetime
from sqlalchemy import func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from fin_bank.core.base import Base
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from fin_bank.models.User import User

class Assignment(Base):
    __tablename__ = 'assignments'

    def __repr__(self)->str:
        return f"Assignment(client={self.client.fullname!r}, manager={self.manager.fullname!r})"

    id: Mapped[int] = mapped_column(primary_key=True)
    client_id: Mapped[int] = mapped_column(ForeignKey('users.id'),nullable=False, unique=True)
    manager_id: Mapped[int] = mapped_column(ForeignKey('users.id'),nullable=False)
    assignment_date: Mapped[datetime] = mapped_column(DateTime(timezone=True),server_default=func.now())

    client:Mapped["User"] = relationship(foreign_keys=[client_id],back_populates="assignment")
    manager:Mapped["User"] = relationship(foreign_keys=[manager_id],back_populates="assignments")