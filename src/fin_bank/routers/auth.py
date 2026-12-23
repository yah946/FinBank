from fastapi import APIRouter, Depends
from fastapi.security import OAuth2PasswordRequestForm

from fin_bank.services.AuthService import (
    AuthService,
    get_auth_service
)

from fin_bank.schemas.Auth import TokenResponse


router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


@router.post("/login", response_model=TokenResponse)
async def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    service: AuthService = Depends(get_auth_service)
):
    return await service.login(
        email=form_data.username,
        password=form_data.password
    )