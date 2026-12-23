from collections.abc import Sequence
from sqlalchemy import select, func
from sqlalchemy.orm import selectinload
from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from fin_bank.database.config import get_session
from fin_bank.models.User import User


class UserRepository:
    
    def __init__(self,session: AsyncSession):
        self.session = session
    
    async def create(self, user: User)->User:
        self.session.add(user)
        await self.session.flush()
        await self.session.refresh(user)
        return user
    
    async def get_all(self, offset:int, limit:int)->Sequence[User]|None:
        result = await self.session.execute(select(User).order_by(User.created_at.desc()).offset(offset).limit(limit))
        return result.scalars().all()
    
    async def count(self) -> int:
        result = await self.session.execute(select(func.count()).select_from(User))
        return result.scalar_one()
    
    async def get_by_id(self, id: int)->User|None:
        return await self.session.get(User,id)
    
    async def get_by_email(self,email:str)->User|None:
        stmt = select(User).options(selectinload(User.role)).where(User.email == email)
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()
    
    async def update(self, user: User)->User:
        await self.session.flush()
        await self.session.refresh(user)
        return user
    
    async def delete(self, user: User):
        await self.session.delete(user)
        await self.session.flush()
        return True










def get_user_repository(session: AsyncSession = Depends(get_session))->UserRepository:
    return UserRepository(session)