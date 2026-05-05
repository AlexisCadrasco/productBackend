from typing import List
from fastapi import APIRouter, Depends, Query, status
from app.api.v1.schemas.producto_schemas import ProductoCreate, ProductoUpdate, ProductoResponse
from app.application.services.producto_service import ProductoService
from app.api.dependencies import get_producto_service

router = APIRouter(prefix="/productos", tags=["Productos"])

@router.get("/", response_model=List[ProductoResponse])
def get_productos(
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100),
    service: ProductoService = Depends(get_producto_service)
):
    productos = service.get_all_productos(skip=skip, limit=limit)
    # Pydantic v2 from_attributes mapeará las dataclasses al response model
    return productos

@router.get("/{id}", response_model=ProductoResponse)
def get_producto(id: int, service: ProductoService = Depends(get_producto_service)):
    producto = service.get_producto_by_id(id)
    return producto

@router.post("/", response_model=ProductoResponse, status_code=status.HTTP_201_CREATED)
def create_producto(
    producto_in: ProductoCreate,
    service: ProductoService = Depends(get_producto_service)
):
    producto = service.create_producto(
        nombre=producto_in.nombre,
        precio=producto_in.precio,
        descripcion=producto_in.descripcion
    )
    return producto

@router.put("/{id}", response_model=ProductoResponse)
def update_producto(
    id: int,
    producto_in: ProductoUpdate,
    service: ProductoService = Depends(get_producto_service)
):
    producto = service.update_producto(
        id=id,
        nombre=producto_in.nombre,
        precio=producto_in.precio,
        descripcion=producto_in.descripcion
    )
    return producto

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_producto(id: int, service: ProductoService = Depends(get_producto_service)):
    service.delete_producto(id)
