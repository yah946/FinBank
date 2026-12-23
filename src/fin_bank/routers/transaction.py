from fastapi import APIRouter, Depends, HTTPException, status

from fin_bank.models.Transaction import TransactionType

from fin_bank.schemas.Transaction import (
    TransactionCreate,
    TransactionResponse
)

from fin_bank.services.TransactionService import (
    TransactionService,
    get_transaction_service
)


router = APIRouter(
    prefix="/transactions",
    tags=["Transactions"]
)


@router.post(
    "/",
    response_model=TransactionResponse,
    status_code=status.HTTP_201_CREATED
)
async def create(
    data: TransactionCreate,
    service: TransactionService = Depends(get_transaction_service)
):
    try:
        return await service.create(data)
    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(error)
        )


@router.get(
    "/",
    response_model=list[TransactionResponse]
)
async def index(
    service: TransactionService = Depends(get_transaction_service)
):
    return await service.index()


@router.get(
    "/type/{type}",
    response_model=list[TransactionResponse]
)
async def get_by_type(
    type: TransactionType,
    service: TransactionService = Depends(get_transaction_service)
):
    return await service.get_by_type(type)


@router.get(
    "/{id}",
    response_model=TransactionResponse
)
async def show(
    id: int,
    service: TransactionService = Depends(get_transaction_service)
):
    try:
        return await service.show(id)
    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(error)
        )


@router.delete(
    "/{id}",
    status_code=status.HTTP_204_NO_CONTENT
)
async def delete(
    id: int,
    service: TransactionService = Depends(get_transaction_service)
):
    try:
        await service.delete(id)
    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(error)
        )