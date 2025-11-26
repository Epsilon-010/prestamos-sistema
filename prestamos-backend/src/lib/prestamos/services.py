from sqlalchemy import select
from sqlalchemy.orm import selectinload
from src.database.database_config import AsyncSessionLocal
from src.lib.prestamos.models import Prestamos
from src.lib.prestamos.models import PrestamoEstado
from uuid import UUID
from src.lib.users.models import Users
from src.lib.products.models import Products
from datetime import datetime 


class PrestamosServices:

    def __init__(self, async_session=AsyncSessionLocal):
        self._async_session = async_session


    async def create_prestamo(self, id_product,user_name):


        async with self._async_session() as session:
            id_user = await session.scalar(select(Users.Id).where(Users.User_Name == user_name))
            nuevo = Prestamos(
                Id_Product=id_product,
                Id_User=id_user
            )

            producto = await session.scalar(select(Products).where(Products.Id == id_product))
            producto.Status = False
            session.add(nuevo)
            await session.commit()
            await session.refresh(nuevo)

            nuevo = await session.scalar(
                select(Prestamos)
                .where(Prestamos.Id == nuevo.Id)
                .options(
                    selectinload(Prestamos.product),
                    selectinload(Prestamos.user)
                )
            )

            return nuevo
    
    async def get_prestamos(self):
        async with self._async_session() as session:
            result = await session.scalars(
                select(Prestamos)
                .options(
                    selectinload(Prestamos.product),
                    selectinload(Prestamos.user)
                )
            )
            return result.all()

    async def get_prestamo_by_id(self, prestamo_id):
        async with self._async_session() as session:
            return await session.scalar(
                select(Prestamos)
                .where(Prestamos.Id == prestamo_id)
                .options(
                    selectinload(Prestamos.product),
                    selectinload(Prestamos.user)
                )
            )
    
    async def change_prestamo_status(self,prestamo_id:UUID,estado:PrestamoEstado):
        async with self._async_session() as session:
            prestamo = await session.scalar(select(Prestamos).where(Prestamos.Id == prestamo_id))
            if not prestamo:
                return None
            prestamo.Status = estado
            await session.commit()

            result = await session.scalar(
                select(Prestamos)
                .where(Prestamos.Id == prestamo_id)
                .options(
                    selectinload(Prestamos.product),
                    selectinload(Prestamos.user)
                )
            )
            return result
    
    async def accept_prestamo(self,prestamo_id:UUID,response:bool):
        if response:
            return await self.change_prestamo_status(prestamo_id,PrestamoEstado.En_Curso)
        else:
            return await self.change_prestamo_status(prestamo_id,PrestamoEstado.Rechazado)




    async def get_prestamo_by_status(self,estado:PrestamoEstado,user_name:str):
        async with self._async_session() as session:
            user_id = await session.scalar(select(Users.Id).where(Users.User_Name == user_name))
            result = await session.scalars(
                select(Prestamos)
                .where(Prestamos.Status == estado,Prestamos.Id_User==user_id)
                .options(
                    selectinload(Prestamos.product),
                    selectinload(Prestamos.user)
                )
            )
            prestamo = result.all()
            return prestamo
    

    async def get_prestamo_by_area_admin(self, estado: PrestamoEstado, user_name: str):
        async with self._async_session() as session:
            
            area = await session.scalar(
                select(Users.Area).where(Users.User_Name == user_name)
            )

            if not area:
                return []  

        
            result = await session.scalars(
                select(Prestamos)
                .join(Prestamos.product)  
                .options(
                    selectinload(Prestamos.product),
                    selectinload(Prestamos.user)
                )
                .where(
                    Prestamos.Status == estado,
                    Prestamos.product.has(Products.Department == area)  
                )
            )

            prestamos = result.all()
            return prestamos

    async def update_return_date(self, prestamo_id: UUID, return_date: datetime):
        if return_date.tzinfo:
            return_date = return_date.replace(tzinfo=None)

        async with self._async_session() as session:
            prestamo = await session.get(Prestamos, prestamo_id)
            if not prestamo:
                return None

            prestamo.Return_Date = return_date
            prestamo.Status = PrestamoEstado.Finalizado
            await session.commit()

        
            result = await session.execute(
                select(Prestamos)
                .options(
                    selectinload(Prestamos.product),
                    selectinload(Prestamos.user)
                )
                .where(Prestamos.Id == prestamo_id)
            )
            return result.scalar_one_or_none()


    async def delete_prestamo(self, prestamo_id):
        async with self._async_session() as session:
            prestamo = await session.scalar(
                select(Prestamos).where(Prestamos.Id == prestamo_id)
            )
            if not prestamo:
                return False
            await session.delete(prestamo)
            await session.commit()
            return True
    