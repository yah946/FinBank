from fastapi import Depends, HTTPException, status

from fin_bank.core.security import Auth
from fin_bank.models.User import UserStatus
from fin_bank.repositories.UserRepository import (
    UserRepository,
    get_user_repository
)


class AuthService:

    def __init__(self, repository: UserRepository):
        self.repository = repository

    async def login(self, email: str, password: str):

        user = await self.repository.get_by_email(email)

        if not user or not Auth.verify_password(password, user.password):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid email or password"
            )

        if user.status != UserStatus.ACTIVE:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="User account is not active"
            )

        access_token = Auth.create_access_token(
            user_id=user.id,
            role=user.role.name
        )

        refresh_token = Auth.create_refresh_token(user_id=user.id)

        return {
            "access_token": access_token,
            "refresh_token": refresh_token,
            "token_type": "bearer"
        }


def get_auth_service(
    repository: UserRepository = Depends(get_user_repository)
):
    return AuthService(repository)