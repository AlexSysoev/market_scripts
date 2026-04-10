from pydantic import BaseModel, EmailStr

class UserCreate(BaseModel):
    email: EmailStr
    password: str
    full_name: str
    is_active: bool
    description: str
    is_superuser: bool
    
class UserUpdate(BaseModel):
    email: EmailStr | None = None
    full_name: str | None = None
    is_active: bool | None = None
    is_superuser: bool | None = None
    description: str | None = None
    password: str | None = None 

class UserResponse(BaseModel):
    id: int
    email: EmailStr
    full_name: str
    description: str
    is_active: bool
    is_superuser: bool
    
    
    class Config:
        from_attributes = True