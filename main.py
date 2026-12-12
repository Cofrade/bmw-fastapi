from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="BMW API")

# Esto es un modelo de datos - define cómo tiene que ser un coche
class Coche(BaseModel):
    modelo: str
    año: int
    color: str
    potencia: int

# Base de datos falsa en memoria (una lista)
coches = []
contador_id = 1

# GET /coches - Listar todos los coches
@app.get("/coches")
def get_coches():
    return coches

# POST /coches - Añadir un coche nuevo
@app.post("/coches", status_code=201)
def crear_coche(coche: Coche):
    global contador_id
    nuevo_coche = {
        "id": contador_id,
        "modelo": coche.modelo,
        "año": coche.año,
        "color": coche.color,
        "potencia": coche.potencia
    }
    coches.append(nuevo_coche)
    contador_id += 1
    return nuevo_coche

# GET /coches/{id} - Ver un coche específico
@app.get("/coches/{id}")
def get_coche(id: int):
    for coche in coches:
        if coche["id"] == id:
            return coche
    raise HTTPException(status_code=404, detail="Coche no encontrado")

# PUT /coches/{id} - Editar un coche
@app.put("/coches/{id}")
def editar_coche(id: int, coche_actualizado: Coche):
    for i, coche in enumerate(coches):
        if coche["id"] == id:
            coches[i] = {
                "id": id,
                "modelo": coche_actualizado.modelo,
                "año": coche_actualizado.año,
                "color": coche_actualizado.color,
                "potencia": coche_actualizado.potencia
            }
            return coches[i]
    raise HTTPException(status_code=404, detail="Coche no encontrado")

# DELETE /coches/{id} - Eliminar un coche
@app.delete("/coches/{id}")
def eliminar_coche(id: int):
    for i, coche in enumerate(coches):
        if coche["id"] == id:
            coches.pop(i)
            return {"mensaje": f"Coche {id} eliminado correctamente"}
    raise HTTPException(status_code=404, detail="Coche no encontrado")

# GET /stats - Estadísticas del garaje
@app.get("/stats")
def get_stats():
    if not coches:
        raise HTTPException(status_code=404, detail="No hay coches en el garaje")

    mas_potente = max(coches, key=lambda x: x["potencia"])
    menos_potente = min(coches, key=lambda x: x["potencia"])
    media_potencia = sum(c["potencia"] for c in coches) / len(coches)

    return {
        "total_coches": len(coches),
        "media_potencia": round(media_potencia),
        "mas_potente": mas_potente["modelo"],
        "menos_potente": menos_potente["modelo"]
    }
