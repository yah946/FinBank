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
from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import TYPE_CHECKING
from fin_bank.core.base import Base

if TYPE_CHECKING:
    from fin_bank.models.Role import Role
    from fin_bank.models.Account import Account
    from fin_bank.models.Assignment import Assignment

class UserStatus(Enum):
    ACTIVE = "active"
    BLOCKED = "blocked"
    
class User(Base):
    __tablename__ = 'users'

    def __repr__(self)->str:
        return f"User(id={self.id!r}, fullname={self.fullname!r}, status={self.status!r}, role={self.role.name!r})"

    @property
    def fullname(self)->str:
        return self.first_name + " " + self.last_name
    
    id:Mapped[int] = mapped_column(primary_key=True)
    first_name:Mapped[str] = mapped_column(String(10),nullable=False)
    last_name:Mapped[str] = mapped_column(String(10),nullable=False)
    email:Mapped[str] = mapped_column(String(100),unique=True,nullable=False)
    password:Mapped[str] = mapped_column(String(255),nullable=False)
    status:Mapped[UserStatus] = mapped_column(SQLAlchemyEnum(UserStatus),default=UserStatus.ACTIVE,nullable=False)
    role_id:Mapped[int] = mapped_column(ForeignKey('roles.id',ondelete="CASCADE"),nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True),server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True),server_default=func.now(),onupdate=func.now())

    role: Mapped["Role"] = relationship(back_populates="users")
    accounts: Mapped[list["Account"]] = relationship(back_populates="client")
    assignment: Mapped["Assignment"] = relationship(foreign_keys="Assignment.client_id",back_populates="client")
    assignments: Mapped[list["Assignment"]] = relationship(foreign_keys="Assignment.manager_id",back_populates="manager")