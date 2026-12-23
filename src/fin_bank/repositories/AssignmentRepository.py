from collections.abc import Sequence

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import Depends

from fin_bank.database.config import get_session
from fin_bank.models.Assignment import Assignment


class AssignmentRepository:

    def __init__(self, session: AsyncSession):
        self.session = session

    async def create(self, assignment: Assignment) -> Assignment:
        self.session.add(assignment)
        await self.session.flush()
        await self.session.refresh(assignment)
        return assignment

    async def get_by_id(self, id: int) -> Assignment | None:
        return await self.session.get(Assignment, id)

    async def get_by_client_id(self, client_id: int) -> Assignment | None:
        stmt = select(Assignment).where(
            Assignment.client_id == client_id
        )
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()

    async def get_by_manager_id(
        self,
        manager_id: int
    ) -> Sequence[Assignment]:

        stmt = select(Assignment).where(
            Assignment.manager_id == manager_id
        )
        result = await self.session.execute(stmt)
        return result.scalars().all()

    async def get_all(self) -> Sequence[Assignment]:
        stmt = select(Assignment).order_by(
            Assignment.assignment_date.desc()
        )
        result = await self.session.execute(stmt)
        return result.scalars().all()

    async def update(self, assignment: Assignment) -> Assignment:
        await self.session.flush()
        await self.session.refresh(assignment)
        return assignment

    async def delete(self, assignment: Assignment) -> None:
        await self.session.delete(assignment)
        await self.session.flush()


async def get_assignment_repository(
    session: AsyncSession = Depends(get_session)
) -> AssignmentRepository:

    return AssignmentRepository(session)