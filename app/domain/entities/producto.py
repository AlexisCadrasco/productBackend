from dataclasses import dataclass
from typing import Optional
from app.core.exceptions import ValidationException

@dataclass
class Producto:
    id: Optional[int]
    nombre: str
    precio: float
    descripcion: Optional[str] = None

    def __post_init__(self):
        self.validate()

    def validate(self):
        if not self.nombre or len(self.nombre) < 3:
            raise ValidationException("El nombre del producto debe tener al menos 3 caracteres.")
        if self.precio is None or self.precio <= 0:
            raise ValidationException("El precio del producto debe ser mayor a 0.")
