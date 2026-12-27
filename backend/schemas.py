### backend/schemas.py
from pydantic import BaseModel


class UserCreate(BaseModel):
    username: str
    password: str


class UserResponse(BaseModel):
    id: int
    username: str

    class Config:
        orm_mode = True


class DiagramCreate(BaseModel):
    name: str
    data: str
    user_id: int
