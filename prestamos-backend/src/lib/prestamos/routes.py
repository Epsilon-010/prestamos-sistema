from fastapi import APIRouter, HTTPException, status
from uuid import UUID
from src.lib.prestamos.services import PrestamosServices
from src.lib.prestamos.schemas import PrestamoCreateRequest,PrestamosUpdateRequest,PrestamosResponse,PrestamoResponseUser
from src.lib.prestamos.models import PrestamoEstado

prestamos_routes = APIRouter(prefix="/prestamos", tags=["Prestamos"])
service = PrestamosServices()


@prestamos_routes.post("/add", response_model=PrestamosResponse)
async def create_prestamo(request: PrestamoCreateRequest):

    nuevo = await service.create_prestamo(
        id_product=request.Id_Product,
        user_name=request.User_Name
    )

    return nuevo


@prestamos_routes.get("/", response_model=list[PrestamosResponse])
async def get_prestamos():
    prestamos = await service.get_prestamos()
    return prestamos


@prestamos_routes.get("/{prestamo_id}", response_model=PrestamosResponse)
async def get_prestamo_by_id(prestamo_id: UUID):
    prestamo = await service.get_prestamo_by_id(prestamo_id)
    if not prestamo:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Préstamo no encontrado"
        )
    return prestamo

@prestamos_routes.get("/search/status",response_model=list[PrestamoResponseUser])
async def get_prestamo_by_status(estado:str,user_name:str):
    prestamo = await service.get_prestamo_by_status(estado,user_name)
    if not prestamo:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Préstamo no encontrado"
        )
    return prestamo

@prestamos_routes.get("/search/status/admin",response_model=list[PrestamosResponse])
async def get_prestamo_by_status(estado:str,user_name:str):
    prestamo = await service.get_prestamo_by_area_admin(estado,user_name)
    if not prestamo:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Préstamo no encontrado"
        )
    return prestamo

@prestamos_routes.post("/request/{prestamo_id}")
async def accept_prestamo(prestamo_id:UUID,respuesta:bool):
    prestamo = await service.accept_prestamo(prestamo_id,respuesta)
    return prestamo

@prestamos_routes.patch("/modify/{prestamo_id}", response_model=PrestamosResponse)
async def update_return_date(prestamo_id: UUID, request: PrestamosUpdateRequest):
    prestamo = await service.update_return_date(prestamo_id, request.Return_Date)
    if not prestamo:
       return []
    return prestamo


@prestamos_routes.delete("/delete/{prestamo_id}")
async def delete_prestamo(prestamo_id: UUID):
    deleted = await service.delete_prestamo(prestamo_id)
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Préstamo no encontrado"
        )
    return {"message": "Préstamo eliminado correctamente"}

