from sqlalchemy.orm import Session
from typing import List, Optional
from app.repos.user_dao import UserDAO
from app.dtos.user_schema import UserCreate, UserInDB
from app.models.user_model import User
from fastapi import HTTPException, status

class UserService:
    def __init__(self, db: Session):
        self.user_dao = UserDAO(db)

    def get_all_users(self, skip: int = 0, limit: int = 100) -> List[UserInDB]:
        users = self.user_dao.get_user(skip, limit)
        return users

    def create_new_user(self, user_in: UserCreate) -> UserInDB:
        db_user = self.user_dao.get_user_by_email(email=user_in.email)
        if db_user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already registered",
            )

        return self.user_dao.create_user(user_in)


