# BMW FastAPI

REST API completa para gestionar una colección de coches BMW.
Construida con FastAPI y Python.

## Endpoints

- `GET /coches` — Listar todos los coches
- `POST /coches` — Añadir un coche nuevo
- `GET /coches/{id}` — Ver un coche específico
- `PUT /coches/{id}` — Editar un coche
- `DELETE /coches/{id}` — Eliminar un coche
- `GET /stats` — Estadísticas del garage

## Cómo ejecutarlo

```bash
pip install fastapi uvicorn
python3 -m uvicorn main:app --reload
```

Entra a http://127.0.0.1:8000/docs para ver la documentación automática.

## Tecnologías

- Python
- FastAPI
- Pydantic
- Uvicorn
