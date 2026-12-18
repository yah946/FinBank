from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field

class RoleCreate(BaseModel):
    name: str = Field(min_length=4, max_length=10)

class RoleUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=4, max_length=10)

class RoleResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    created_at: datetime
    updated_at: datetime