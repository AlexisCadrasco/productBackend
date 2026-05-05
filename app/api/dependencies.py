from fastapi import Depends
from sqlmodel import Session
from app.infrastructure.db.session import get_session
from app.infrastructure.repositories.producto_repository_impl import ProductoRepositoryImpl
from app.application.services.producto_service import ProductoService
from app.domain.repositories.producto_repository import ProductoRepository

def get_producto_repository(session: Session = Depends(get_session)) -> ProductoRepository:
    return ProductoRepositoryImpl(session)

def get_producto_service(repository: ProductoRepository = Depends(get_producto_repository)) -> ProductoService:
    return ProductoService(repository)
