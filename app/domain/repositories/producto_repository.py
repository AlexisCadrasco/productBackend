from abc import ABC, abstractmethod
from typing import List, Optional
from app.domain.entities.producto import Producto

class ProductoRepository(ABC):
    
    @abstractmethod
    def get_all(self, skip: int = 0, limit: int = 10) -> List[Producto]:
        pass

    @abstractmethod
    def get_by_id(self, id: int) -> Optional[Producto]:
        pass

    @abstractmethod
    def save(self, producto: Producto) -> Producto:
        pass

    @abstractmethod
    def update(self, producto: Producto) -> Producto:
        pass

    @abstractmethod
    def delete(self, id: int) -> None:
        pass
