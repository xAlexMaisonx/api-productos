from fastapi import FastAPI, HTTPException

app = FastAPI(title="API de Tareas")

tareas = []
siguiente_id = 1

@app.get("/")
def inicio():
    return {"mensaje": "API de Tareas funcionando"}

# TODO 1: GET /tareas -> devolver la lista completa
@app.get("/tareas")
def obtener_tareas():
    return tareas

# TODO 2: POST /tareas -> agregar una tarea nueva
@app.post("/tareas")
def crear_tarea(titulo: str):
    global siguiente_id
    nueva_tarea = {
        "id": siguiente_id,
        "titulo": titulo,
        "completada": False
    }
    tareas.append(nueva_tarea)
    siguiente_id += 1
    return nueva_tarea

# TODO 3: GET /tareas/{tarea_id} -> devolver una tarea o 404
@app.get("/tareas/{tarea_id}")
def obtener_tarea(tarea_id: int):
    for tarea in tareas:
        if tarea["id"] == tarea_id:
            return tarea
    raise HTTPException(status_code=404, detail="Tarea no encontrada")

# TODO 4: DELETE /tareas/{tarea_id} -> eliminar una tarea
@app.delete("/tareas/{tarea_id}")
def eliminar_tarea(tarea_id: int):
    for tarea in tareas:
        if tarea["id"] == tarea_id:
            tareas.remove(tarea)
            return {"mensaje": f"Tarea {tarea_id} eliminada"}
    raise HTTPException(status_code=404, detail="Tarea no encontrada")

@app.put("/tareas/{tarea_id}/completar")
def completar_tarea(tarea_id: int):
    for tarea in tareas:
        if tarea["id"] == tarea_id:
            tarea["completada"] = True
            return tarea
    raise HTTPException(status_code=404, detail="Tarea no encontrada")