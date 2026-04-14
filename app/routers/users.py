from fastapi import APIRouter, HTTPException, Depends, status
from app.repositoties.user_repository import UserRepository
from app.schemas.user import UserResponse, UserCreate, UserUpdate
from app.core.security import get_password_hash
from app.core.dependencies import get_current_super_user
from app.models.user import User


router = APIRouter(prefix="/api/users", tags=["users"])

@router.post("/", response_model=UserResponse)
async def add_user(user_data: UserCreate, current_user:User = Depends(get_current_super_user) ):
    existing_user = await UserRepository.get_user_by_email(email=user_data.email)
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )
    
    hashed_password = get_password_hash(user_data.password)
    user_dict = user_data.model_dump()
    del user_dict['password']
    user_dict["hashed_password"] = hashed_password
    
    new_user = User(**user_dict)    
    new_user = await UserRepository.create_user(user=new_user)
    return new_user

@router.get("/", response_model=list[UserResponse])
async def get_users(current_user: User = Depends(get_current_super_user)):
    return await UserRepository.get_users()

@router.get("/{user_id}", response_model=UserResponse)
async def get_user(user_id: int, current_user: User = Depends(get_current_super_user)):
    return await UserRepository.get_user_by_id(id=user_id)

@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_user(user_id: int, current_user: User = Depends(get_current_super_user)):
    """Удаление пользователя"""
    deleted = await UserRepository.delete_user(user_id=user_id)
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )    

@router.patch("/{user_id}", response_model=UserResponse)
async def update_user(
    user_id: int, 
    user_data: UserUpdate,  # нужно создать эту схему
    current_user: User = Depends(get_current_super_user)
):
    """Обновление пользователя"""
    existing_user = await UserRepository.get_user_by_id(id=user_id)
    if not existing_user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    user_dict = user_data.model_dump(exclude_unset=True)  # только переданные поля
    # Если пароль передан — хэшируем его
    if "password" in user_dict and user_dict["password"]:
        user_dict["hashed_password"] = get_password_hash(user_dict["password"])
        del user_dict["password"]  # удаляем plaintext пароль    
    updated_user = await UserRepository.update_user(user_id=user_id, **user_dict)
    return updated_user    