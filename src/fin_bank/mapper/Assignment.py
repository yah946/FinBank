from collections.abc import Sequence

from fin_bank.models.Assignment import Assignment
from fin_bank.schemas.Assignment import (
    AssignmentCreate,
    AssignmentResponse
)


class AssignmentMapper:

    @staticmethod
    def to_model(data: AssignmentCreate) -> Assignment:
        return Assignment(
            client_id=data.client_id,
            manager_id=data.manager_id
        )

    @staticmethod
    def update_model(
        entity: Assignment,
        data: AssignmentCreate
    ) -> Assignment:

        fields = data.model_dump(exclude_unset=True)

        for key, value in fields.items():
            if value is not None:
                setattr(entity, key, value)

        return entity

    @staticmethod
    def to_read(entity: Assignment) -> AssignmentResponse:
        return AssignmentResponse.model_validate(entity)

    @staticmethod
    def to_read_list(
        entities: Sequence[Assignment]
    ) -> list[AssignmentResponse]:

        return [
            AssignmentMapper.to_read(entity)
            for entity in entities
        ]