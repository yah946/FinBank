from sqlalchemy import select
from fastapi import Depends
from sqlalchemy.orm import selectinload
from sqlalchemy.ext.asyncio import AsyncSession

from fin_bank.models.Transaction import Transaction, TransactionType
from fin_bank.database.config import get_session


class TransactionRepository:

    def __init__(self, session: AsyncSession):
        self.session = session

    async def create(self, entity: Transaction):
        self.session.add(entity)

        await self.session.flush()
        await self.session.refresh(entity)

        return entity

    async def get_by_id(self, id: int):

        stmt = (
            select(Transaction)
            .options(
                selectinload(Transaction.deposit),
                selectinload(Transaction.withdraw),
                selectinload(Transaction.transfer)
            )
            .where(Transaction.id == id)
        )

        result = await self.session.execute(stmt)

        return result.scalar_one_or_none()

    async def get_all(self):

        stmt = (
            select(Transaction)
            .options(
                selectinload(Transaction.deposit),
                selectinload(Transaction.withdraw),
                selectinload(Transaction.transfer)
            )
            .order_by(Transaction.created_at.desc())
        )

        result = await self.session.execute(stmt)

        return result.scalars().all()

    async def get_by_type(self, type: TransactionType):

        stmt = (
            select(Transaction)
            .options(
                selectinload(Transaction.deposit),
                selectinload(Transaction.withdraw),
                selectinload(Transaction.transfer)
            )
            .where(Transaction.type == type)
        )

        result = await self.session.execute(stmt)

        return result.scalars().all()

    async def delete(self, entity: Transaction):

        await self.session.delete(entity)
        await self.session.flush()

        return True

    
async def get_transaction_repository(
    session: AsyncSession = Depends(get_session)
) -> TransactionRepository:

    return TransactionRepository(session)