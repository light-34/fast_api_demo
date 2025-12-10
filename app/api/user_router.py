from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from typing import List

# Import our components
from app.dtos.user_schema import UserCreate, UserInDB
from app.services.user_service import UserService
from app.core.database import get_db

# APIRouter for defining endpoints
router = APIRouter(
    prefix="/users",
    tags=["users"]
)

@router.post(
    "/",
    response_model=UserInDB,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new User"
)
async def create_user(
    user_in: UserCreate,
    db: Session = Depends(get_db)
):
    """
    Handles user creation request.
    1. Validates input using UserCreate DTO (Pydantic).
    2. Calls the UserService to perform business logic.
    3. Returns the created user using UserInDB DTO.
    """
    user_service = UserService(db=db)
    new_user = user_service.create_new_user(user_in=user_in)
    return new_user

@router.get(
    "/",
    response_model=List[UserInDB],
    summary="Retrieve a list of all Users"
)
async def read_users(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """
    Handles request to retrieve a list of users.
    Delegates fetching to the UserService.
    """
    user_service = UserService(db=db)
    users = user_service.get_all_users(skip=skip, limit=limit)
    return users