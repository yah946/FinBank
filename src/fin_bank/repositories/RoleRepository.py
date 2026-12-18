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
        role = Role(name=role.name)
        self.session.add(role)
        await self.session.flush()
        await self.session.refresh(role)
        return role 
        
    async def get_by_id(self,id:int)->Role|None:
        return await self.session.get(Role, id)

    async def get_by_name(self,name:str)->Role|None:
        stmt = select(Role).where(Role.name == name)
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none() 

    async def get_all(self)->Sequence[Role]|None:
        stmt = select(Role).order_by(Role.created_at.desc())
        res = await self.session.execute(stmt)
        return res.scalars.all()

    async def update(self, id:int)->Role|None:
        role = await self.session.get(Role,id)
        if role is None:
            return None
        changes = data.model_dump(exclude_unset=True)
        for field, value in changes.items():
            setattr(role, field, value)
        await self.session.flush()
        await self.session.refresh(role)
        return role

    async def delete(self,id:int)->bool:
        role = await self.session.get(Role,id)
        if role is None:
            return False
        await self.session.delete(role)
        await self.session.flush()
        return True


async def get_role_repository(session: AsyncSession = Depends(get_session)) -> RoleRepository:
    return RoleRepository(session)


    #     async def get_by_name(self, name: str) -> Role | None:
    #     stmt = select(Role).where(Role.name == name)
    #     result = await self.session.execute(stmt)
    #     return result.scalar_one_or_none()




    # async def create(self, name: str)->Role:
    #     role = Role(name=name)
    #     self.session.add(role)
    #     await self.session.flush()
    #     await self.session.refresh(role)
    #     return role

    # async def show(self, role_id: int)->Role|None:
    #     return await session.get(Role,role_id)
    
   

    # async def list_all(session: AsyncSession)->Sequence[Role]:
    #     stmt = select(Role).order_by(Role.created_at.desc())
    #     res = await session.execute(stmt)
    #     return res.scalars.all()

    # async def updated(session: AsyncSession, role_id: int, data: RoleUpdate)->Role|None:
    #     role = await session.get(Role,role_id)
    #     if role is None:
    #         return None
    #     changes = data.model_dump(exclude_unset=True)
    #     for field, value in changes.items():
    #         setattr(role, field, value)
    #     await session.flush()
    #     await session.refresh(role)
    #     return role

    # async def delete(session: AsyncSession, role_id: int)->bool:
    #     role = await session.get(Role,role_id)
    #     if role is None:
    #         return False
    #     await session.delete(role)
    #     await session.flush()
    #     return True