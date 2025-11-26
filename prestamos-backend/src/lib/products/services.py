from sqlalchemy import select
from src.database.database_config import AsyncSessionLocal
from src.lib.products.models import Products
from src.database.database_config import imagekit
from fastapi import UploadFile
from imagekitio.models.UploadFileRequestOptions import UploadFileRequestOptions
import tempfile
from src.lib.users.models import Users

class ProductsServices:

    def __init__(self, async_session=AsyncSessionLocal):
        self._async_session = async_session

    async def get_products(self):
        async with self._async_session() as session:
            result = await session.scalars(select(Products))
            return result.all()

    async def get_product_by_id(self, product_id):
        async with self._async_session() as session:
            return await session.scalar(
                select(Products).where(Products.Id == product_id)
            )
    
    async def upload_image(self, file: UploadFile, folder: str = "/products/") -> str:
        if not file:
            raise ValueError("No se recibió ningún archivo")
        
        
        with tempfile.NamedTemporaryFile(delete=False) as tmp:
            content = await file.read()
            tmp.write(content)
            tmp_path = tmp.name

        
        result = imagekit.upload_file(
            file=open(tmp_path, "rb"),
            file_name=file.filename,
            options=UploadFileRequestOptions(
                folder=folder,
                use_unique_file_name=True
            )
        )

        return result.url
        


    async def create_product(self, data,user_name):
        async with self._async_session() as session:
            department_product = await session.scalar(select(Users.Area).where(Users.User_Name == user_name))
            new_product = Products(
                Product_Name=data.Product_Name,
                Description=data.Description,
                Num_Product=data.Num_Product,
                Category=data.Category,
                Department=department_product,
                Status=data.Status,
                Image_Url=data.Image_Url,
            )
            session.add(new_product)
            await session.commit()
            await session.refresh(new_product)
            return new_product

    async def update_product(self, product_id, data, file: UploadFile | None = None):
        async with self._async_session() as session:
            product = await session.scalar(
                select(Products).where(Products.Id == product_id)
            )
            if not product:
                return None

            if file:
                new_url = await self.upload_image(file)
                setattr(product, "Image_Url", new_url)

            for field, value in data.model_dump(exclude_unset=True).items():
                setattr(product, field, value)

            await session.commit()
            await session.refresh(product)
            return product

    async def delete_product(self, product_id):
        async with self._async_session() as session:
            product = await session.scalar(
                select(Products).where(Products.Id == product_id)
            )
            if not product:
                return False

            await session.delete(product)
            await session.commit()
            return True

    async def get_products_by_status(self):
        async with self._async_session() as session:
            result = await session.scalars(select(Products).where(Products.Status == True))
            products = result.all()
            return products