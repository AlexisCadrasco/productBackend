from typing import List, Optional
from sqlmodel import Session, select
from app.domain.entities.producto import Producto
from app.domain.repositories.producto_repository import ProductoRepository
from app.infrastructure.db.models import ProductoModel

class ProductoRepositoryImpl(ProductoRepository):
    def __init__(self, session: Session):
        self._session = session

    def _to_domain(self, model: ProductoModel) -> Producto:
        return Producto(
            id=model.id,
            nombre=model.nombre,
            precio=model.precio,
            descripcion=model.descripcion
        )

    def _to_model(self, entity: Producto) -> ProductoModel:
        return ProductoModel(
            id=entity.id,
            nombre=entity.nombre,
            precio=entity.precio,
            descripcion=entity.descripcion
        )

    def get_all(self, skip: int = 0, limit: int = 10) -> List[Producto]:
        statement = select(ProductoModel).offset(skip).limit(limit)
        results = self._session.exec(statement).all()
        return [self._to_domain(r) for r in results]

    def get_by_id(self, id: int) -> Optional[Producto]:
        model = self._session.get(ProductoModel, id)
        if model:
            return self._to_domain(model)
        return None

    def save(self, producto: Producto) -> Producto:
        model = self._to_model(producto)
        self._session.add(model)
        self._session.commit()
        self._session.refresh(model)
        return self._to_domain(model)

    def update(self, producto: Producto) -> Producto:
        model = self._session.get(ProductoModel, producto.id)
        if model:
            model.nombre = producto.nombre
            model.precio = producto.precio
            model.descripcion = producto.descripcion
            self._session.add(model)
            self._session.commit()
            self._session.refresh(model)
            return self._to_domain(model)
        raise ValueError(f"Producto con id {producto.id} no encontrado en BD")

    def delete(self, id: int) -> None:
        model = self._session.get(ProductoModel, id)
        if model:
            self._session.delete(model)
            self._session.commit()
