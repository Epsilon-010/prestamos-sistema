from fastapi import APIRouter, HTTPException,UploadFile,File,Form
from fastapi import status as s
from src.lib.products.services import ProductsServices
from src.lib.products.schemas import ProductCreateRequest,ProductUpdateRequest,ProductInventoryResponse,ProductObjectResponse,ProductActiveResponse
from uuid import UUID

router = APIRouter(prefix="/products", tags=["Products"])


@router.get("/inventory", response_model=list[ProductInventoryResponse])
async def get_inventory():
    service = ProductsServices()
    try:
        products = await service.get_products()
        return products
    except Exception:
        raise HTTPException(
            status_code=s.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Error al obtener el inventario de productos"
        )


@router.get("/object", response_model=list[ProductObjectResponse])
async def get_products_object():
    service = ProductsServices()
    try:
        products = await service.get_products()
        return products
    except Exception:
        raise HTTPException(
            status_code=s.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Error al obtener los objetos de productos"
        )

@router.get("/search/status",response_model=list[ProductActiveResponse])
async def get_active_products():
    service = ProductsServices()
    return await service.get_products_by_status()


@router.post("/add", response_model=ProductObjectResponse, status_code=s.HTTP_201_CREATED)
async def create_product(
    user_name:str = Form(...),
    name: str = Form(...),
    num: str = Form(...),
    description: str = Form(...),
    category:str = Form(...),
    status: bool = Form(True),
    file: UploadFile = File(None),
    
):
    service = ProductsServices()
    try:
        data = ProductCreateRequest(
            name=name,
            num=num,
            category=category,
            description=description,
            status=status
        )
        if file:
            data.Image_Url = await service.upload_image(file)

        product = await service.create_product(data,user_name)
        return product

    except ValueError as e:
        raise HTTPException(
            status_code=s.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    except Exception:
        raise HTTPException(
            status_code=s.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Error al crear el producto"
        )
    


@router.patch("/modify/{product_id}", response_model=ProductObjectResponse)
async def update_product(
    product_id: UUID,
    name: str = Form(None),
    num: str = Form(None),
    description: str = Form(None),
    category: str = Form(None),
    department: str = Form(None),
    status: bool = Form(None),
    file: UploadFile = File(None)
):
    service = ProductsServices()

    data = ProductUpdateRequest(
        name=name,
        num=num,
        category=category,
        department=department,
        description=description,
        status=status
    )

    product = await service.update_product(product_id, data, file)
    if not product:
        raise HTTPException(
            status_code=s.HTTP_404_NOT_FOUND,
            detail="Producto no encontrado"
        )
    return product



@router.delete("/delete/{product_id}", status_code=s.HTTP_204_NO_CONTENT)
async def delete_product(product_id: str):
    service = ProductsServices()
    try:
        deleted = await service.delete_product(product_id)
        if not deleted:
            raise HTTPException(
                status_code=s.HTTP_404_NOT_FOUND,
                detail="Producto no encontrado"
            )
        return None
    except HTTPException:
        raise
    except Exception:
        raise HTTPException(
            status_code=s.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Error al eliminar el producto"
        )