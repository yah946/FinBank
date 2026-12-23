from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer

from fin_bank.core.security import Auth
from fin_bank.repositories.UserRepository import (
    UserRepository,
    get_user_repository
)

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")


async def get_current_user(
    token: str = Depends(oauth2_scheme),
    repository: UserRepository = Depends(get_user_repository)
):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"}
    )

    try:
        payload = Auth.decode_token(token)

        if payload.get("type") != "access":
            raise credentials_exception

        user_id = int(payload.get("sub"))

    except (ValueError, TypeError, Exception):
        raise credentials_exception

    user = await repository.get_by_id(user_id)

    if user is None:
        raise credentials_exception

    return user