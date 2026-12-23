from datetime import datetime
from pydantic import BaseModel, ConfigDict

class AssignmentCreate(BaseModel):
    client_id: int
    manager_id: int
    
class AssignmentResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    client_id: int
    manager_id: int
    assignment_date: datetime
