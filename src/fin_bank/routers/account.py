from fastapi import APIRouter, Depends, status, Query
from collections.abc import Sequence

from fin_bank.dependencies.auth import get_current_user
from fin_bank.models.User import User

from fin_bank.schemas.Account import AccountCreate, AccountResponse, AccountUpdate
from fin_bank.services.AccountService import AccountService, get_account_service


router = APIRouter(prefix='/accounts',tags=["Accounts"])

@router.get(path='/',response_model=Sequence[AccountResponse], status_code=status.HTTP_200_OK)
async def get_all(current_user: User = Depends(get_current_user),service: AccountService = Depends(get_account_service)):
    return await service.index()

@router.get(path='/client/{client_id}', response_model=Sequence[AccountResponse], status_code=status.HTTP_200_OK)
async def get_client_accounts(client_id: int, service: AccountService = Depends(get_account_service)):
    return await service.get_client_accounts(client_id)

@router.get(path='/{id}',response_model=AccountResponse, status_code=status.HTTP_200_OK)
async def get_by_id(id:int, service: AccountService = Depends(get_account_service)):
    return await service.show(id)

@router.post(path='/',response_model=AccountResponse, status_code=status.HTTP_201_CREATED)
async def create_account(data: AccountCreate, service: AccountService = Depends(get_account_service)):
    return await service.create(data)

@router.patch(path='/{id}', response_model=AccountResponse, status_code=status.HTTP_200_OK)
async def update_account(id: int, data:AccountUpdate, service: AccountService = Depends(get_account_service)):
    return await service.update(id, data)

@router.delete(path='/{id}', status_code=status.HTTP_204_NO_CONTENT)
async def delete_account(id: int, service: AccountService = Depends(get_account_service)):
    return await service.delete(id)

