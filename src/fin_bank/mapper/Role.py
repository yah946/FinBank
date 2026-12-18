from fin_bank.models.Role import Role
from fin_bank.schemas.Role import (
    RoleCreate,
    RoleResponse,
    RoleUpdate,
)

class RoleMapper:
    
    @staticmethod
    def to_entity(data: RoleCreate) -> Role:
        """Convert a creation DTO into a brand-new (unsaved) Role entity."""
        return Role(name=data.name)

    @staticmethod
    def update_entity(entity: Role, data: RoleUpdate) -> Role:
        """Apply only the provided fields from an update DTO onto an existing Role entity."""
        update_data = data.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            if value is not None:
                setattr(entity, field, value)
        return entity

    @staticmethod
    def to_dto(entity: Role) -> RoleResponse:
        """Convert a Role ORM entity into a RoleResponse DTO."""
        return RoleResponse.model_validate(entity)

    @staticmethod
    def to_dto_list(entities: list[Role]) -> list[RoleResponse]:
        """Convert a list of Role ORM entities into a list of RoleResponse DTOs."""
        return [to_data(entity) for entity in entities]