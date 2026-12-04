from pydantic import BaseModel, Field

from ..core.models import Role


class RegisterIn(BaseModel):
    username: str = Field(min_length=4, max_length=128)
    password: str = Field(min_length=8, max_length=128)
    role: Role = Role.viewer


class LoginIn(BaseModel):
    username: str
    password: str


class TokenOut(BaseModel):
    access_token: str
    token_type: str = "bearer"


class UserOut(BaseModel):
    id: int
    username: str
    role: Role

    class Config:
        from_attributes = True