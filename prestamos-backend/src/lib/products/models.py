from src.database.database_config import Base
from sqlalchemy.orm import Mapped,mapped_column,relationship
from sqlalchemy.dialects.postgresql import UUID
from uuid import uuid4
from sqlalchemy import String,Text,Boolean

class Products(Base):

    __tablename__ = "products"

    Id:Mapped[UUID] = mapped_column(UUID(as_uuid=True),primary_key=True,default=uuid4)
    Product_Name:Mapped[str] = mapped_column(String(50),nullable=False,index=True)
    Description:Mapped[str] = mapped_column(Text,nullable=False)
    Num_Product:Mapped[str] = mapped_column(String(20),nullable=False)
    Category:Mapped[str] = mapped_column(String(50),nullable=False)
    Department:Mapped[str] = mapped_column(String(50),nullable=False)
    Status:Mapped[bool] = mapped_column(Boolean,nullable=False,default=True)
    Image_Url: Mapped[str] = mapped_column(String(255), nullable=True)

    prestamos: Mapped[list["Prestamos"]] = relationship(
        "Prestamos",
        back_populates="product",
        cascade="all, delete-orphan"
    )


    