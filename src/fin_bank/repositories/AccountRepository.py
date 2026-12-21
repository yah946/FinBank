from collections.abc import Sequence
from sqlalchemy import select
from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from fin_bank.database.config import get_session
from fin_bank.models.Account import Account

class AccountRepository:
    
    def __init__(self, session: AsyncSession):
        self.session = session
    
    async def create(self,account:Account)->Account:
        self.session.add(account)
        await self.session.flush()
        await self.session.refresh(account)
        return account
    
    async def get_by_id(self, id:int)->Account|None:
        return await self.session.get(Account,id)
    
    async def get_by_rib(self, rib:str)->Account|None:
        stmt = select(Account).where(Account.rib == rib)
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()
    
    async def get_by_client_id(self,client_id:int)->Sequence[Account]:
        stmt = select(Account).where(Account.client_id == client_id)
        result = await self.session.execute(stmt)
        return result.scalars().all()

    async def get_all(self)->Sequence[Account]:
        result = await self.session.execute(select(Account))
        return result.scalars().all()
    
    async def update(self, account:Account)->Account:
        await self.session.flush()
        await self.session.refresh(account)
        return account

    async def delete(self,account:Account)->None:
        await self.session.delete(account)
        await self.session.flush()



async def get_account_repository(session: AsyncSession = Depends(get_session)) -> AccountRepository:
    return AccountRepository(session)