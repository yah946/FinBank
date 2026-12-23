from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession
from fin_bank.mapper.Assignment import AssignmentMapper
from fin_bank.database.config import get_session
from fin_bank.repositories.AssignmentRepository import (
    AssignmentRepository,
    get_assignment_repository
)
from fin_bank.repositories.UserRepository import (
    UserRepository
)
from fin_bank.schemas.Assignment import (
    AssignmentCreate,
    AssignmentResponse
)


class AssignmentService:

    def __init__(
        self,
        repository: AssignmentRepository,
        user_repository: UserRepository
    ):
        self.repository = repository
        self.user_repository = user_repository

    async def create(
        self,
        data: AssignmentCreate
    ) -> AssignmentResponse:

        client = await self.user_repository.get_by_id(data.client_id)

        if client is None:
            raise ValueError("Client not found")

        manager = await self.user_repository.get_by_id(data.manager_id)

        if manager is None:
            raise ValueError("Manager not found")

        existing = await self.repository.get_by_client_id(data.client_id)

        if existing:
            raise ValueError("Client already has an assignment")

        entity = AssignmentMapper.to_model(data)

        assignment = await self.repository.create(entity)

        return AssignmentMapper.to_read(assignment)

    async def show(self, id: int) -> AssignmentResponse:

        assignment = await self.repository.get_by_id(id)

        if assignment is None:
            raise ValueError("Assignment not found")

        return AssignmentMapper.to_read(assignment)

    async def index(self) -> list[AssignmentResponse]:

        assignments = await self.repository.get_all()

        return AssignmentMapper.to_read_list(assignments)

    async def get_by_client(self, client_id: int) -> AssignmentResponse:

        assignment = await self.repository.get_by_client_id(client_id)

        if assignment is None:
            raise ValueError("Assignment not found")

        return AssignmentMapper.to_read(assignment)

    async def get_by_manager(
        self,
        manager_id: int
    ) -> list[AssignmentResponse]:

        assignments = await self.repository.get_by_manager_id(manager_id)

        return AssignmentMapper.to_read_list(assignments)

    async def delete(self, id: int) -> None:

        assignment = await self.repository.get_by_id(id)

        if assignment is None:
            raise ValueError("Assignment not found")

        await self.repository.delete(assignment)


async def get_assignment_service(session: AsyncSession = Depends(get_session)) -> AssignmentService:
    return AssignmentService(AssignmentRepository(session), UserRepository(session))