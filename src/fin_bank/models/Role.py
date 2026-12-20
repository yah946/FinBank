from typing import List
from sqlalchemy import String
from sqlalchemy import DateTime
from datetime import datetime
from sqlalchemy import func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import TYPE_CHECKING
from fin_bank.core.base import Base

if TYPE_CHECKING:
    from fin_bank.models.User import User

class Role(Base):
    __tablename__ = 'roles'
    def __repr__(self)->str:
        return f"Role(name={self.name})"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(10),unique=True,nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True),server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True),server_default=func.now(),onupdate=func.now())

    users: Mapped[list["User"]] = relationship(back_populates="role")