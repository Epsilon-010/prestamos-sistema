from sqlalchemy import select
from src.database.database_config import AsyncSessionLocal
from src.lib.users.models import Users


class UserServices:

    def __init__(self, async_session=AsyncSessionLocal):
        self._async_session = async_session

    async def get_users(self):
        async with self._async_session() as session:
            result = await session.scalars(select(Users))
            return result.all()

    async def get_user_by_id(self, user_id):
        async with self._async_session() as session:
            return await session.scalar(
                select(Users).where(Users.Id == user_id)
            )

    async def create_user(self, data):
        async with self._async_session() as session:
            new_user = Users(
                Name=data.Name,
                Last_Name=data.Last_Name,
                User_Name=data.User_Name,
                Rol = data.Rol,
                Area = data.Area
            )
            session.add(new_user)
            await session.commit()
            await session.refresh(new_user)
            return new_user

    async def update_user(self, user_id, data):
        async with self._async_session() as session:
            user = await session.scalar(
                select(Users).where(Users.Id == user_id)
            )
            if not user:
                return None

            for field, value in data.model_dump(exclude_unset=True).items():
                setattr(user, field, value)

            await session.commit()
            await session.refresh(user)
            return user

    async def delete_user(self, user_id):
        async with self._async_session() as session:
            user = await session.scalar(
                select(Users).where(Users.Id == user_id)
            )
            if not user:
                return False

            await session.delete(user)
            await session.commit()
            return True
    
    async def get_user_rol(self,user_name):
        async with self._async_session() as session:
            user_rol = await session.scalar(select(Users.Rol).where(Users.User_Name == user_name))
            if user_rol:
                return user_rol
            return None
