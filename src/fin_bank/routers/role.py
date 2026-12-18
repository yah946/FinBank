from fastapi import APIRouter, Depends, status
from collections.abc import Sequence

from fin_bank.schemas.Role import RoleCreate, RoleResponse, RoleUpdate
from fin_bank.services.RoleService import RoleService, get_role_service

router = APIRouter(prefix="/roles", tags=["Roles"])
# ----------------------------------
# Create New Role
# -----------------------------------
@router.post("/", response_model=RoleResponse,status_code=status.HTTP_201_CREATED)
async def create_role(data: RoleCreate, service: RoleService = Depends(get_role_service)):
    role = await service.create(data)
    return role
# ----------------------------------
# Display Spesific Role
# -----------------------------------
# @router.get("/{id}", response_model=RoleResponse, status_code=status.HTTP_200_OK)
# async def get_role(id: int, service: RoleService = Depends(get_role_service)):
#     role = await service.show(id)
#     return role
# # ----------------------------------
# # Display All Roles
# # -----------------------------------
# @router.get("/", response_model=Sequence[RoleResponse], status_code=status.HTTP_200_OK)
# async def get_all(service: RoleService = Depends(get_role_service)):
#     roles = await service.index()
#     return roles
# # ----------------------------------
# # Update existed Role
# # -----------------------------------
# @router.patch("/{id}", response_model=RoleResponse, status_code=status.HTTP_200_OK)
# async def update_role(id: int, data: RoleUpdate, service: RoleService = Depends(get_role_service)):
#     role = await service.update(id)
#     return role
# # ----------------------------------
# # Delete Role
# # -----------------------------------
# @router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
# async def delete_role(id: int, service: RoleService = Depends(get_role_service))->None:
#     await service.delete(id)
    