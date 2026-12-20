from fastapi import APIRouter, Depends, status, Query
from collections.abc import Sequence

from fin_bank.schemas.User import UserCreate, UserResponse, UserUpdate, PaginatedResponse
from fin_bank.services.UserService import UserService, get_user_service

router = APIRouter(prefix="/users", tags=["Users"])
# ----------------------------------
# Create New User
# -----------------------------------
@router.post("/", response_model=UserResponse,status_code=status.HTTP_201_CREATED)
async def create_user(data: UserCreate, service: UserService = Depends(get_user_service)):
    return await service.create(data)
# ----------------------------------
# Display Spesific User
# -----------------------------------
@router.get("/{id}", response_model=UserResponse, status_code=status.HTTP_200_OK)
async def get_user(id: int, service: UserService = Depends(get_user_service)):
    return await service.get_by_id(id)
# # ----------------------------------
# # Display All Users
# # -----------------------------------
@router.get("/", response_model=PaginatedResponse)
async def get_users(page: int = Query(1, ge=1),size: int = Query(10, ge=1, le=100),service: UserService = Depends(get_user_service)):
    return await service.index(page, size)
# # ----------------------------------
# # Update existed User
# # -----------------------------------
@router.patch("/{id}", response_model=UserResponse, status_code=status.HTTP_200_OK)
async def update_user(id: int, data: UserUpdate, service: UserService = Depends(get_user_service)):
    return await service.update(id, data)
# # ----------------------------------
# # Delete User
# # -----------------------------------
@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_user(id: int, service: UserService = Depends(get_user_service))->None:
    await service.delete(id)
    