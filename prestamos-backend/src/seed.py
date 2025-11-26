import asyncio
from uuid import uuid4
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from src.database.database_config import AsyncSessionLocal, create_tables
from src.lib.users.models import Users

async def seed_users():
    async with AsyncSessionLocal() as session:
        await create_tables()

        result = await session.execute(select(Users))
        existing_users = result.scalars().all()

        if not existing_users:
            user1 = Users(
                User_Name="coordinacion_ing",
                Name="Juan",
                Last_Name="Pérez",
                Rol="admin",
                Area="Ingenieria"
            )
            user2 = Users(
                User_Name="014421789",
                Name="Pablo",
                Last_Name="López",
                Rol="user",
                Area="Ingenieria"
            )
            session.add_all([user1, user2])
            await session.commit()

if __name__ == "__main__":
    asyncio.run(seed_users())