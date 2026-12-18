
from fastapi import Depends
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
        existing_role = await self.repository.get_by_name(data.name)
    
        if existing_role:
            raise ValueError("Role already exists")
        
        entity = RoleMapper.to_entity(data)
        role = await self.repository.create(entity)

        return RoleMapper.to_dto(role)
    
    async def show(self, id: int):
        role = await self.repository.get_by_id()
        if role is None:
            raise ValueError("Role Not Found")
        return RoleMapper.to_entity(role)

async def get_role_service(repository: RoleRepository = Depends(get_role_repository)) -> RoleService:
    return RoleService(repository)