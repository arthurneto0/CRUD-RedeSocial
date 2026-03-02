from fastapi import FastAPI, APIRouter, status
from services import user_service
from schemas.user import UserCreate, UserResponse, UserUpdate

router = APIRouter(prefix="/users", tags=["Users"])

@router.post("/", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def create(user: UserCreate):
    user = user_service.create_user(user)
    return user
    
@router.get("/", response_model=list[UserResponse], status_code=status.HTTP_200_OK)
async def list_users():
    users = user_service.list_users()
    return users

@router.get("/{user_id}", response_model=UserResponse, status_code=status.HTTP_200_OK)
async def get_user(user_id: int):
    user = user_service.get_user(user_id)
    return user

@router.patch("/{user_id}", response_model=UserResponse, status_code=status.HTTP_200_OK)
async def updateUserName(user_id: int, name: str | None = None):
    user_service.updateUser(user_id, name)
    return user_service.users[user_id]

@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
async def deleteUser(user_id: int):
    user_service.deleteUser(user_id)
    return None
    