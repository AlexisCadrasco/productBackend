from typing import Optional
from sqlmodel import SQLModel, Field

class ProductoModel(SQLModel, table=True):
    __tablename__ = "productos"

    id: Optional[int] = Field(default=None, primary_key=True)
    nombre: str
    precio: float
    descripcion: Optional[str] = None
