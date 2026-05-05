from typing import List, Optional
from app.domain.entities.producto import Producto
from app.domain.repositories.producto_repository import ProductoRepository
from app.core.exceptions import EntityNotFoundException

class ProductoService:
    def __init__(self, repository: ProductoRepository):
        self._repository = repository

    def get_all_productos(self, skip: int = 0, limit: int = 10) -> List[Producto]:
        return self._repository.get_all(skip=skip, limit=limit)

    def get_producto_by_id(self, id: int) -> Producto:
        producto = self._repository.get_by_id(id)
        if not producto:
            raise EntityNotFoundException("Producto", id)
        return producto

    def create_producto(self, nombre: str, precio: float, descripcion: Optional[str] = None) -> Producto:
        producto = Producto(id=None, nombre=nombre, precio=precio, descripcion=descripcion)
        # La validación se hace en el __post_init__ de Producto
        return self._repository.save(producto)

    def update_producto(self, id: int, nombre: str, precio: float, descripcion: Optional[str] = None) -> Producto:
        producto_existente = self.get_producto_by_id(id)
        
        # Actualizamos los campos de la entidad de dominio
        producto_existente.nombre = nombre
        producto_existente.precio = precio
        producto_existente.descripcion = descripcion
        
        # Volvemos a validar la entidad tras los cambios
        producto_existente.validate()
        
        return self._repository.update(producto_existente)

    def delete_producto(self, id: int) -> None:
        # Verificamos si existe antes de eliminar
        self.get_producto_by_id(id)
        self._repository.delete(id)
