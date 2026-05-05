from typing import Optional
from pydantic import BaseModel, ConfigDict, Field

class ProductoCreate(BaseModel):
    nombre: str = Field(..., min_length=3, description="Nombre del producto")
    precio: float = Field(..., gt=0, description="Precio del producto, debe ser mayor a 0")
    descripcion: Optional[str] = Field(default=None, description="Descripción opcional")

class ProductoUpdate(BaseModel):
    nombre: str = Field(..., min_length=3, description="Nombre del producto")
    precio: float = Field(..., gt=0, description="Precio del producto, debe ser mayor a 0")
    descripcion: Optional[str] = Field(default=None, description="Descripción opcional")

class ProductoResponse(BaseModel):
    id: int
    nombre: str
    precio: float
    descripcion: Optional[str] = None
    
    model_config = ConfigDict(from_attributes=True)
