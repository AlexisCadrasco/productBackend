from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse
from sqlmodel import SQLModel

from app.core.exceptions import EntityNotFoundException, ValidationException, DomainException
from app.infrastructure.db.session import engine
from app.api.v1.producto_routes import router as api_router

# Crear las tablas en la BD al inicio
def create_db_and_tables():
    SQLModel.metadata.create_all(engine)

app = FastAPI(
    title="API REST Productos",
    description="API desarrollada con Clean Architecture, FastAPI y SQLModel",
    version="1.0.0",
)

@app.on_event("startup")
def on_startup():
    create_db_and_tables()

# Registro del enrutador
app.include_router(api_router, prefix="/api/v1")

# --- Manejadores de Excepciones ---

@app.exception_handler(EntityNotFoundException)
async def entity_not_found_exception_handler(request: Request, exc: EntityNotFoundException):
    return JSONResponse(
        status_code=status.HTTP_404_NOT_FOUND,
        content={"message": str(exc)},
    )

@app.exception_handler(ValidationException)
async def validation_exception_handler(request: Request, exc: ValidationException):
    return JSONResponse(
        status_code=status.HTTP_400_BAD_REQUEST,
        content={"message": str(exc)},
    )

@app.exception_handler(DomainException)
async def domain_exception_handler(request: Request, exc: DomainException):
    return JSONResponse(
        status_code=status.HTTP_400_BAD_REQUEST,
        content={"message": str(exc)},
    )
