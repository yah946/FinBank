from fastapi import Depends

from fin_bank.models.Transaction import Transaction
from fin_bank.schemas.Transaction import TransactionCreate

from fin_bank.mapper.Transaction import TransactionMapper

from fin_bank.repositories.TransactionRepository import (
    TransactionRepository,
    get_transaction_repository
)


class TransactionService:

    def __init__(self, repository: TransactionRepository):
        self.repository = repository

    async def create(self, data: TransactionCreate):

        if hasattr(data, "source_id"):
            if data.source_id == data.sink_id:
                raise ValueError(
                    "Source and destination accounts must be different."
                )

        entity = TransactionMapper.to_model(data)

        transaction = await self.repository.create(entity)

        return TransactionMapper.to_read(transaction)

    async def show(self, id: int):

        entity = await self.repository.get_by_id(id)

        if not entity:
            raise ValueError("Transaction not found.")

        return TransactionMapper.to_read(entity)

    async def index(self):

        entities = await self.repository.get_all()

        return TransactionMapper.to_read_list(entities)

    async def get_by_type(self, type):

        entities = await self.repository.get_by_type(type)

        return TransactionMapper.to_read_list(entities)

    async def delete(self, id: int):

        entity = await self.repository.get_by_id(id)

        if not entity:
            raise ValueError("Transaction not found.")

        await self.repository.delete(entity)

        return True


def get_transaction_service(
    repository: TransactionRepository = Depends(
        get_transaction_repository
    )
):
    return TransactionService(repository)