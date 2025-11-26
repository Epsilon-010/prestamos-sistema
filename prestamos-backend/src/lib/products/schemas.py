from pydantic import BaseModel,field_validator,Field
from uuid import UUID
from typing import Optional


class ProductBase(BaseModel):
    Product_Name:str = Field(...,alias="name")
    
class ProductCreateRequest(ProductBase):
    Num_Product:str = Field(...,alias="num")
    Description:str = Field(...,alias="description")
    Category:str = Field(...,alias="category")
    Department:Optional[str] | None = Field(None,alias="department")
    Status:bool = Field(alias="status",default=True)
    Image_Url:Optional[str] | None = Field(None,alias="image")

    @field_validator("Status")
    @classmethod
    def validate_status(cls, value:bool) -> bool:
        if not isinstance(value,bool):
            raise ValueError("Estado del objeto incorrecto")
        return value

    @field_validator("Num_Product")
    @classmethod
    def validate_num_product(cls, value:str) -> str:
        if " " in value:
            raise ValueError("El numero de producto no puede tener espacios en blanco")
        return value.strip()

class ProductUpdateRequest(BaseModel):
    Product_Name:str | None = Field(None,alias="name")
    Num_Product:str | None = Field(None,alias="num")
    Description:str | None = Field(None,alias="description")
    Category:str | None = Field(None,alias="category")
    Department:str | None = Field(None,alias="department")
    Status:bool | None = Field(None,alias="status")
    Image_Url:str | None = Field(None,alias="image")

    @field_validator("Product_Name")
    @classmethod
    def validate_name(cls, value:str | None) -> str | None:
        if value is None:
            return value
        if " " in value:
            raise ValueError("El atributo nombre no puede llevar espacios en blanco")
        if not value.isalpha():
            raise ValueError("El atributo nombre solo puede llevar letras")
        return value.strip().title()
    
    @field_validator("Status")
    @classmethod
    def validate_status(cls, value:bool | None) -> bool | None:
        if value is None:
            return value
        if not isinstance(value,bool):
            raise ValueError("Estado del objeto incorrecto")
        return value

    @field_validator("Num_Product")
    @classmethod
    def validate_num_product(cls, value:str|None) -> str | None:
        if value is None:
            return value
        if " " in value:
            raise ValueError("El numero de producto no puede tener espacios en blanco")
        return value.strip()

class ProductInventoryResponse(BaseModel):
    Id:UUID
    Image_Url:str
    Product_Name:str
    Num_Product:str

    model_config = {"from_attributes": True}


class ProductObjectResponse(ProductInventoryResponse):
    Description:str
    Status:bool

    model_config = {"from_attributes":True}

class ProductActiveResponse(BaseModel):
    Id:UUID
    Image_Url:str
    Product_Name:str
    Description:str

    model_config = {"from_attributes":True}

   



        


