from pydantic import BaseModel, EmailStr
from typing import Optional

class UserBase(BaseModel):
    email: EmailStr
    first_name: Optional[str] = None
    last_name: Optional[str] = None

class UserCreate(UserBase):
    password: str

class UserInDB(UserBase):
    id: int

    class Config:
        # Allows conversion from ORM object (like SQLAlchemy User model)
        # to a Pydantic model automatically.
        orm_mode = True