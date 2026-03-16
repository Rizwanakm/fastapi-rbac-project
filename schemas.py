from pydantic import BaseModel
from typing import Optional
from models import StatusEnum, RoleEnum


class UserCreate(BaseModel):
    email: str
    password: str
    role: RoleEnum


class UserLogin(BaseModel):
    email: str
    password: str


class ProjectCreate(BaseModel):
    title: str
    description: Optional[str]


class ProjectUpdate(BaseModel):
    title: Optional[str]
    description: Optional[str]
    status: Optional[StatusEnum]


# RESPONSE SCHEMA
class ProjectResponse(BaseModel):
    id: str
    title: str
    description: Optional[str]
    status: StatusEnum
    owner_id: str

    class Config:
        from_attributes = True