from beanie import Document
from pydantic import BaseModel, EmailStr
from enum import Enum
from typing import Optional

class Role(str, Enum):
    VIEWER = "viewer"
    ANALYST = "analyst"
    ADMIN = "admin"

class Status(str, Enum):
    ACTIVE = "active"
    INACTIVE = "inactive"

class User(Document):
    username: str
    email: EmailStr
    role: Role
    status: Status = Status.ACTIVE

    class Settings:
        name = "users"