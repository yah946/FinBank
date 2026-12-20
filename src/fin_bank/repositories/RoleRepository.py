from collections.abc import Sequence
from sqlalchemy import select
from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from fin_bank.database.config import get_session
from fin_bank.models.Role import Role

class RoleRepository:
    
    def __init__(self, session: AsyncSession):
        self.session = session


    async def create(self,role: Role)->Role:
        self.session.add(role)
        await self.session.flush()
        await self.session.refresh(role)
        return role 
        
    async def get_by_id(self,id:int)->Role|None:
        return await self.session.get(Role, id)

    async def get_by_name(self,name:str)->Role|None:
        result = await self.session.execute(select(Role).where(Role.name == name))
        return result.scalar_one_or_none() 

    async def get_all(self)->Sequence[Role]:
        res = await self.session.execute(select(Role).order_by(Role.created_at.desc()))
        return res.scalars().all()

    async def update(self, role:Role)->Role:
        await self.session.flush()
        await self.session.refresh(role)
        return role

    async def delete(self,role:Role)->None:
        await self.session.delete(role)
        await self.session.flush()


async def get_role_repository(session: AsyncSession = Depends(get_session)) -> RoleRepository:
    return RoleRepository(session)