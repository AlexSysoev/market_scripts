from sqlalchemy import select
from app.models.user import User
from app.db.database import get_db

class UserRepository:
    @classmethod
    async def get_user_by_email(cls, email: str) -> User:
        async with get_db() as session:
            query = select(User).where(User.email == email)
            result = await session.execute(query)
            user = result.scalar_one_or_none()            
            return user
        
    @classmethod
    async def get_user_by_id(cls, id: int) -> User:
        async with get_db() as session:
            query = select(User).where(User.id == id)
            result = await session.execute(query)
            user = result.scalar_one_or_none()
            return user
        
    @classmethod
    async def create_user(cls, user: User) -> User:
        async with get_db() as session:
           
            session.add(user)
            await session.commit()
            await session.refresh(user)
            return user
        
    @classmethod
    async def get_users(cls) -> list[User]:
        async with get_db() as session:
            query = select(User)
            result = await session.execute(query)
            users = result.scalars().all()
            return users 
        
    @classmethod
    async def delete_user(cls, user_id: int) -> bool:
        async with get_db() as session:
            query = select(User).where(User.id == user_id)
            result = await session.execute(query)
            user = result.scalar_one_or_none()
            
            if user is None:
                return False
            
            await session.delete(user)
            await session.commit()
            return True

    @classmethod
    async def update_user(cls, user_id: int, **kwargs) -> User:
        async with get_db() as session:
            query = select(User).where(User.id == user_id)
            result = await session.execute(query)
            user = result.scalar_one_or_none()
            
            if user is None:
                return None
            
            for key, value in kwargs.items():
                if hasattr(user, key):
                    setattr(user, key, value)
            
            await session.commit()
            await session.refresh(user)
            return user      