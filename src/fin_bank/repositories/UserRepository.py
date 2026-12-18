from collections.abc import Sequence
from sqlalchemy import select
from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from fin_bank.database.config import get_session
from fin_bank.models.User import User


class UserRepository:
    
    def __init__(self,session: AsyncSession):
        self._session = session
    
    async def create(self, user: User)->User:
        session.add(user)
        await session.flush()
        await session.refresh(user)

        return user











def get_user_repository(session: AsyncSession = Depends(get_session))->UserRepository:
    return UserRepository(session)