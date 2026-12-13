# BMW FastAPI

API REST para gestionar una colección de coches: consultar, crear, modificar y eliminar. La hice para aprender FastAPI después de [BMW Garage](https://github.com/Cofrade/bmw-garage).

## Rutas

| Método | Ruta | Qué hace |
|---|---|---|
| `GET` | `/coches` | Lista todos los coches |
| `POST` | `/coches` | Añade un coche |
| `GET` | `/coches/{id}` | Muestra un coche |
| `PUT` | `/coches/{id}` | Modifica un coche |
| `DELETE` | `/coches/{id}` | Elimina un coche |
| `GET` | `/stats` | Potencia media, el más potente y el menos potente |

Los datos se validan con Pydantic. Si un coche no existe, la API responde con un error 404.

## Cómo probarlo

```bash
git clone https://github.com/Cofrade/bmw-fastapi.git
cd bmw-fastapi
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload
```

La documentación para probar cada ruta está en http://127.0.0.1:8000/docs.

## Límites

Los datos se guardan en memoria y se pierden al cerrar el programa. El siguiente paso es conectarla a una base de datos.
