from src.database.database_config import Base
from sqlalchemy.orm import Mapped,mapped_column,relationship
from sqlalchemy.dialects.postgresql import UUID
from uuid import uuid4
from sqlalchemy import String


class Users(Base):

    __tablename__ = "users"
    Id:Mapped[UUID] = mapped_column(UUID(as_uuid=True),primary_key=True,default=uuid4)
    User_Name:Mapped[str] = mapped_column(String(20),nullable=False)
    Name:Mapped[str] = mapped_column(String(30),nullable=False,index=True)
    Last_Name:Mapped[str] = mapped_column(String(30),nullable=False)
    Rol:Mapped[str] = mapped_column(String(50),nullable=False)
    Area:Mapped[str] = mapped_column(String(100),nullable=False,index=True)

    prestamos: Mapped[list["Prestamos"]] = relationship(
        "Prestamos",
        back_populates="user",
        cascade="all, delete-orphan"
    )
