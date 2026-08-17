from pydantic import BaseModel
from typing import Literal


class UserCreate(BaseModel):
    username: str
    password: str
    role: Literal["doctor", "pharmacist"]


class UserLogin(BaseModel):
    username: str
    password: str
