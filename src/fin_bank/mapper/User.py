from fin_bank.models.User import User
from typing import Sequence
from fin_bank.schemas.User import (
    UserCreate,
    UserResponse,
    UserUpdate,
)

class UserMapper:
    
    @staticmethod
    def to_model(data: UserCreate, hashed_password: str) -> User:
        """Convert a creation DTO into a brand-new (unsaved) User entity."""
        return User(
            first_name = data.first_name,
            last_name = data.last_name,
            email = data.email,
            password = hashed_password,
            status = data.status,
            role_id = data.role_id
        )

    @staticmethod
    def update_model(user: User, data: UserUpdate, hashed_password: str|None) -> User:
        """Apply only the provided fields from an update DTO onto an existing User entity."""
        fields = data.model_dump(exclude_unset=True, exclude_none=True)

        if hashed_password is not None:
            fields["password"] = hashed_password

        for key, value in fields.items():
            setattr(user, key, value)
                
        return user
        
    @staticmethod
    def to_read(user: User) -> UserResponse:
        """Convert a User ORM entity into a UserResponse DTO."""
        return UserResponse.model_validate(user)

    @staticmethod
    def to_read_list(users: Sequence[User]) -> Sequence[UserResponse]:
        """Convert a list of User ORM entities into a list of UserResponse DTOs."""
        return [UserMapper.to_read(user) for user in users]