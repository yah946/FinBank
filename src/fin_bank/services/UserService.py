from fastapi import Depends
from fin_bank.mapper.User import UserMapper
import bcrypt
from fin_bank.repositories.UserRepository import (
    UserRepository,
    get_user_repository,
)
from fin_bank.schemas.User import (
    UserCreate,
    UserUpdate,
    UserResponse,
    PaginatedResponse
)

class UserService():

    def __init__(self,repository: UserRepository):
        self.repository = repository

    async def index(self, page:int, size:int):
        offset = (page-1)*size

        users = await self.repository.get_all(offset=offset,limit=size)

        total = await self.repository.count()

        return PaginatedResponse(
            items=UserMapper.to_read_list(users),
            total = total,
            page = page,
            size = size,
            pages = (total+size-1)//size
        )
    
    async def create(self, data:UserCreate):
        email = await self.repository.get_by_email(data.email)
        if email:
            raise ValueError("Email already exists")
        hashed_password = bcrypt.hashpw(data.password.encode("utf-8"),bcrypt.gensalt(rounds=12)).decode("utf-8")
        user = UserMapper.to_model(data,hashed_password)
        user = await self.repository.create(user)
        return UserMapper.to_read(user)
    
    async def get_by_id(self, id: int):
        return await self.repository.get_by_id(id)
    
    async def update(self, id, data:UserUpdate):
        user = await self.repository.get_by_id(id)
        if not user:
            return None
        fields = data.model_dump(exclude_unset=True, exclude_none=True)
        hashed_password = None
        if 'password' in fields:
            hashed_password = bcrypt.hashpw(fields.pop("password"), bcrypt.gensalt(rounds=12))
        if "email" in fields:
            existing = await self.repository.get_by_email(fields["email"])
            if existing and existing.id != user_id:
                raise ValueError("Email already exists")
        data_without_password = UserUpdate(**fields)
        update_model(user, data_without_password, hashed_password)
        await self.repository.update(user)
        return UserMapper.to_read(user)
    
    async def delete(self, user_id: int):
        user = await self.repository.get_by_id(user_id)
        if not user:
            return False
        await self.repository.delete(user)
        return True


async def get_user_service(repository: UserRepository = Depends(get_user_repository)) -> UserService:
    return UserService(repository)