from fastapi import Depends
from typing import Sequence
from fin_bank.mapper.Role import RoleMapper
from fin_bank.repositories.RoleRepository import (
    RoleRepository,
    get_role_repository,
)
from fin_bank.schemas.Role import (
    RoleCreate,
    RoleUpdate,
    RoleResponse,
)


class RoleService:

    def __init__(self, repository: RoleRepository):
        self.repository = repository
    
    async def create(self, data:RoleCreate)->RoleResponse:
        role = await self.repository.get_by_name(data.name)
        if role:
            raise ValueError("Role already exists")
        role = RoleMapper.to_model(data)
        role = await self.repository.create(role)
        return RoleMapper.to_read(role)
    
    async def show(self, id: int)->RoleResponse:
        role = await self.repository.get_by_id(id)
        if role is None:
            raise ValueError("Role Not Found")
        return RoleMapper.to_read(role)
    
    async def index(self) -> Sequence[RoleResponse]:
        roles = await self.repository.get_all()
        return RoleMapper.to_read_list(roles)
    
    async def update(self, id: int, data: RoleUpdate) -> RoleResponse:
        role = await self.repository.get_by_id(id)
        if role is None:
            raise ValueError("Role not found")
        if data.name is not None:
            existing = await self.repository.get_by_name(data.name)
            if existing and existing.id != id:
                raise ValueError("Role already exists")
        RoleMapper.update_model(role, data)
        await self.repository.update(role)
        return RoleMapper.to_read(role)

    async def delete(self, id: int) -> None:
        role = await self.repository.get_by_id(id)
        if role is None:
            raise ValueError("Role not found")
        await self.repository.delete(role)




async def get_role_service(repository: RoleRepository = Depends(get_role_repository)) -> RoleService:
    return RoleService(repository)