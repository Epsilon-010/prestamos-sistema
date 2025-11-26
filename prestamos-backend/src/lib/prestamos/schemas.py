from pydantic import BaseModel,Field,field_validator
from uuid import UUID
from datetime import datetime
from src.lib.products.schemas import ProductObjectResponse,ProductActiveResponse
from src.lib.users.schemas import UserResponse
from src.lib.prestamos.models import PrestamoEstado

class PrestamoCreateRequest(BaseModel):
    Id_Product:UUID = Field(...,alias="product")
    User_Name:str = Field(...,alias="user")

class PrestamosUpdateRequest(BaseModel):
    Return_Date:datetime = Field(...,alias="return date")


class PrestamosResponse(BaseModel):
    Id:UUID
    Request_Date:datetime
    Return_Date:datetime | None
    Status:PrestamoEstado
    product:ProductObjectResponse
    user:UserResponse

    model_config = {
        "from_attributes":True
    }

class PrestamoResponseUser(BaseModel):
    Id:UUID
    Request_Date:datetime
    Return_Date:datetime | None
    Status:PrestamoEstado
    product:ProductActiveResponse

    model_config = {
        "from_attributes":True
    }





