# API REST de Productos - Clean Architecture

Este proyecto implementa una API REST para la gestión de productos, diseñada bajo los principios de **Clean Architecture**.

## Stack Tecnológico
- Python 3.10+
- FastAPI
- SQLModel / SQLAlchemy
- PostgreSQL
- Pydantic

## Estructura del Proyecto

El proyecto está dividido estrictamente en capas:
- **Domain**: Entidades puras y puertos (interfaces) sin dependencias externas.
- **Application**: Casos de uso (servicios) que orquestan el dominio.
- **Infrastructure**: Implementación de repositorios y acceso a datos usando SQLModel.
- **API (Presentation)**: Controladores FastAPI y esquemas Pydantic para entrada/salida.

## Instalación

1. Clona el repositorio.
2. Crea un entorno virtual:
   ```bash
   python -m venv venv
   source venv/bin/activate  # En Windows: venv\Scripts\activate
   ```
3. Instala las dependencias:
   ```bash
   pip install -r requirements.txt
   ```
4. Configura las variables de entorno en el archivo `.env`:
   ```env
   DATABASE_URL=postgresql://usuario:password@localhost:5432/productos_db
   ```

## Ejecución

1. Inicia el servidor con Uvicorn:
   ```bash
   uvicorn app.main:app --reload
   ```
2. La API estará disponible en `http://localhost:8000`.

## Documentación de la API (Swagger)

Puedes interactuar con los endpoints utilizando la interfaz de Swagger UI generada automáticamente por FastAPI.

Accede a: [http://localhost:8000/docs](http://localhost:8000/docs)

### Endpoints Principales
- `GET /api/v1/productos`: Lista productos (con paginación usando `skip` y `limit`).
- `GET /api/v1/productos/{id}`: Obtiene un producto por ID.
- `POST /api/v1/productos`: Crea un nuevo producto.
- `PUT /api/v1/productos/{id}`: Actualiza un producto existente.
- `DELETE /api/v1/productos/{id}`: Elimina un producto.
