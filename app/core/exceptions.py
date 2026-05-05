class DomainException(Exception):
    """Excepción base para errores de dominio."""
    pass

class EntityNotFoundException(DomainException):
    """Excepción cuando no se encuentra una entidad."""
    def __init__(self, entity_name: str, entity_id: int):
        self.entity_name = entity_name
        self.entity_id = entity_id
        super().__init__(f"{entity_name} con id {entity_id} no encontrado.")

class ValidationException(DomainException):
    """Excepción para errores de validación de negocio."""
    pass
