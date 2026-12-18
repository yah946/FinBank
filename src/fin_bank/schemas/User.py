from datatime import datetime
from pydantic import BaseModel, ConfigDict, Field, EmailStr

class UserCreate(BaseModel):
    first_name:str = Field(min_length=3,max_length=10)
    last_name:str = Field(min_length=2,max_length=10)
    email:EmailStr
    password: str = Field(min_length=8, max_length=128)
    status:UserStatus

class UserUpdate(BaseModel):
    first_name:str | None = Field(default=None, min_length=3,max_length=10)
    last_name:str | None = Field(default=None, min_length=2,max_length=10)
    email:EmailStr | None = Field(default=None, )
    password: str | None = Field(default=None, min_length=8, max_length=128)
    status:UserStatus | None = Field(default=None, )

class UserRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    first_name:str
    last_name:str  
    email:EmailStr
    status:UserStatus
    role_id:int
    created_at: datatime
    updated_at: datatime
