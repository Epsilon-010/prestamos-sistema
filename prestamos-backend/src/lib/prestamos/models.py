from src.database.database_config import Base
from sqlalchemy import String,ForeignKey,DateTime,func,Boolean,Enum
from datetime import datetime
from sqlalchemy.dialects.postgresql import UUID
from uuid import uuid4
from sqlalchemy.orm import Mapped,mapped_column,relationship
from enum import Enum as PyEnum

class PrestamoEstado(str, PyEnum):
    Pendiente = "Pendiente"
    En_Curso = "En Curso"
    Finalizado = "Finalizado"
    Rechazado = "Rechazado"

    class Config:
        orm_mode = True

class Prestamos(Base):

    __tablename__ = "prestamos"
    Id:Mapped[UUID] = mapped_column(UUID(as_uuid=True),primary_key=True,default=uuid4)
    Id_Product:Mapped[UUID] = mapped_column(UUID(as_uuid=True),ForeignKey("products.Id"))
    Id_User:Mapped[UUID] = mapped_column(UUID(as_uuid=True),ForeignKey("users.Id"))
    Request_Date:Mapped[datetime] = mapped_column(DateTime,nullable=False,server_default=func.current_timestamp())
    Return_Date:Mapped[datetime] = mapped_column(DateTime,nullable=True,default=None)
    Status:Mapped[PrestamoEstado] = mapped_column(Enum(PrestamoEstado, name="prestamo_estado_enum"),
    nullable=False,
    default=PrestamoEstado.Pendiente)
    

    product: Mapped["Products"] = relationship("Products", back_populates="prestamos")
    user: Mapped["Users"] = relationship("Users", back_populates="prestamos")