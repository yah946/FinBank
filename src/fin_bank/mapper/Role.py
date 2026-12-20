from fin_bank.models.Role import Role
from typing import Sequence
from fin_bank.schemas.Role import (
    RoleCreate,
    RoleResponse,
    RoleUpdate,
)

class RoleMapper:
    
    @staticmethod
    def to_model(data: RoleCreate) -> Role:
        """Convert a creation DTO into a brand-new (unsaved) Role entity."""
        return Role(name=data.name)

    @staticmethod
    def update_model(role: Role, data: RoleUpdate) -> Role:
        """Apply only the provided fields from an update DTO onto an existing Role role."""
        fields = data.model_dump(exclude_unset=True)
        for field, value in fields.items():
            if value is not None:
                setattr(role, field, value)
        return role

    @staticmethod
    def to_read(role: Role) -> RoleResponse:
        """Convert a Role ORM entity into a RoleResponse DTO."""
        return RoleResponse.model_validate(role)

    @staticmethod
    def to_read_list(roles: Sequence[Role]) -> Sequence[RoleResponse]:
        """Convert a list of Role ORM roles into a list of RoleResponse DTOs."""
        return [RoleMapper.to_read(role) for role in roles]