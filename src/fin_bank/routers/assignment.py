from fastapi import APIRouter, Depends, HTTPException, status

from fin_bank.schemas.Assignment import (
    AssignmentCreate,
    AssignmentResponse
)

from fin_bank.services.AssignmentService import (
    AssignmentService,
    get_assignment_service
)


router = APIRouter(
    prefix="/assignments",
    tags=["Assignments"]
)


@router.post(
    "/",
    response_model=AssignmentResponse,
    status_code=status.HTTP_201_CREATED
)
async def create_assignment(
    data: AssignmentCreate,
    service: AssignmentService = Depends(get_assignment_service)
):
    try:
        return await service.create(data)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get(
    "/",
    response_model=list[AssignmentResponse]
)
async def get_all(
    service: AssignmentService = Depends(get_assignment_service)
):
    return await service.index()


@router.get(
    "/client/{client_id}",
    response_model=AssignmentResponse
)
async def get_by_client(
    client_id: int,
    service: AssignmentService = Depends(get_assignment_service)
):
    try:
        return await service.get_by_client(client_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.get(
    "/manager/{manager_id}",
    response_model=list[AssignmentResponse]
)
async def get_by_manager(
    manager_id: int,
    service: AssignmentService = Depends(get_assignment_service)
):
    return await service.get_by_manager(manager_id)


@router.get(
    "/{id}",
    response_model=AssignmentResponse
)
async def get_by_id(
    id: int,
    service: AssignmentService = Depends(get_assignment_service)
):
    try:
        return await service.show(id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.delete(
    "/{id}",
    status_code=status.HTTP_204_NO_CONTENT
)
async def delete_assignment(
    id: int,
    service: AssignmentService = Depends(get_assignment_service)
):
    try:
        await service.delete(id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))