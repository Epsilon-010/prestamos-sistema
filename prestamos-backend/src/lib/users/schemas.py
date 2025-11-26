from pydantic import BaseModel,Field,field_validator
from uuid import UUID

class UserCreateRequest(BaseModel):
    Name:str = Field(...,max_length=30,alias="name")
    Last_Name:str = Field(...,max_length=30,alias="last name")
    User_Name:str = Field(...,max_length=20,alias="user")
    Rol:str = Field(...,max_length=50,alias="rol")
    Area:str = Field(...,max_length=100,alias="area")

    @field_validator("Name","Last_Name")
    @classmethod
    def validate_name_last_name(cls, value:str) -> str:
        if " " in value:
            raise ValueError("El apellido o nombre no pueden tener espacios en blanco")
        if not value.isalpha():
            raise ValueError("El apellido o nombre solo pueden contener letras")
        return value.strip().title()
    
    

    

class UserUpdateRequest(BaseModel):
    Name:str | None = Field(None,max_length=30,alias="name")
    Last_Name:str | None = Field(None,max_length=30,alias="last name")
    User_Name:str | None = Field(None,max_length=20,alias="user")
    Rol:str | None = Field(None,max_length=50,alias="rol")
    Area:str | None = Field(None,max_length=100,alias="area")

    @field_validator("Name","Last_Name")
    @classmethod
    def validate_name_last_name(cls, value:str | None) -> str | None:
        if value is None:
            return value
        if " " in value:
            raise ValueError("El apellido o nombre no pueden tener espacios en blanco")
        if not value.isalpha():
            raise ValueError("El apellido o nombre solo pueden contener letras")
        return value.strip().title()
    
    

    


class UserResponse(BaseModel):
    Id:UUID
    Name:str
    Last_Name:str

    model_config = {
        "from_attributes":True
    }

