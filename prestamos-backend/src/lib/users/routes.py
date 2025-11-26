from fastapi import APIRouter, HTTPException, status
from src.lib.users.services import UserServices
from src.lib.users.schemas import UserCreateRequest, UserUpdateRequest, UserResponse

router = APIRouter(prefix="/users", tags=["Users"])


@router.get("/", response_model=list[UserResponse])
async def get_users():
    service = UserServices()
    users = await service.get_users()
    return users

@router.get("/rol")
async def get_user_rol(user_name: str):
    service = UserServices()
    rol = await service.get_user_rol(user_name)

    if not rol:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Usuario no encontrado"
        )

    return {"rol": rol.lower()}

@router.get("/{user_id}", response_model=UserResponse)
async def get_user(user_id: str):
    service = UserServices()
    user = await service.get_user_by_id(user_id)
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Usuario no encontrado")
    return user



@router.post("/add", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def create_user(data: UserCreateRequest):
    service = UserServices()
    user = await service.create_user(data)
    return user


@router.patch("/modify/{user_id}", response_model=UserResponse)
async def update_user(user_id: str, data: UserUpdateRequest):
    service = UserServices()
    updated = await service.update_user(user_id, data)
    if not updated:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Usuario no encontrado")
    return updated


@router.delete("/delete/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_user(user_id: str):
    service = UserServices()
    deleted = await service.delete_user(user_id)
    if not deleted:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Usuario no encontrado")
    return None

