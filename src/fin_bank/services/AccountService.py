from fastapi import Depends
from typing import Sequence
from fin_bank.mapper.Account import AccountMapper
from fin_bank.repositories.AccountRepository import (
    AccountRepository,
    get_account_repository,
)
from sqlalchemy.ext.asyncio import AsyncSession
from fin_bank.database.config import get_session
from fin_bank.repositories.UserRepository import UserRepository
from fin_bank.schemas.Account import (
    AccountCreate,
    AccountUpdate,
    AccountResponse,
)

class AccountService:
    def __init__(self, repository:AccountRepository, user_repository:UserRepository):
        self.repository = repository
        self.user_repository = user_repository

    async def create(self, data):
        client = await self.user_repository.get_by_id(data.client_id)
        if client is None:
            raise ValueError("Client Not found")
        account = AccountMapper.to_model(data)
        while await self.repository.get_by_rib(account.rib):
            account = AccountMapper.to_model(data)

        account = await self.repository.create(account)
        account = await self.repository.create(account)
        return AccountMapper.to_read(account)
    
    async def show(self, id:int):
        account = await self.repository.get_by_id(id)
        if account is None:
            raise Exception('account not found')
        return AccountMapper.to_read(account)
    
    async def get_client_accounts(self, client_id:int):
        client = await self.user_repository.get_by_id(client_id)
        if client is None:
            raise ValueError('Client not found')
        accounts = await self.repository.get_by_client_id(client_id)
        return AccountMapper.to_read_list(accounts)

    async def index(self):
        accounts = await self.repository.get_all()
        return AccountMapper.to_read_list(accounts)
    
    async def update(self, id:int, data):
        account = await self.repository.get_by_id(id)
        if account is None:
            raise Exception('account not found')
        account = AccountMapper.update_model(account,data)
        await self.repository.update(account)
        return AccountMapper.to_read(account)
    
    async def delete(self, id: int) -> None:
        account = await self.repository.get_by_id(id)
        if account is None:
            raise Exception('Account not found')
        await self.repository.delete(account)


async def get_account_service(session: AsyncSession = Depends(get_session))->AccountService:
    return AccountService(AccountRepository(session),UserRepository(session))