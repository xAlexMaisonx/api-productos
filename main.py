from fastapi import FastAPI, HTTPException, Depends
from sqlmodel import Session, select
from models import Producto
from database import crear_tablas, obtener_sesion

app = FastAPI(title="API de Productos")

@app.on_event("startup")
def al_iniciar():
    crear_tablas()

@app.get("/")
def inicio():
    return {"mensaje": "API de Productos con base de datos funcionando"}

@app.post("/productos", response_model=Producto, status_code=201)
def crear_producto(producto: Producto, session: Session = Depends(obtener_sesion)):
    session.add(producto)
    session.commit()
    session.refresh(producto)
    return producto

@app.get("/productos")
def listar_productos(session: Session = Depends(obtener_sesion)):
    return session.exec(select(Producto)).all()

@app.get("/productos/{producto_id}")
def obtener_producto(producto_id: int, session: Session = Depends(obtener_sesion)):
    producto = session.get(Producto, producto_id)
    if not producto:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return producto

@app.put("/productos/{producto_id}")
def actualizar_producto(producto_id: int, datos: Producto, session: Session = Depends(obtener_sesion)):
    producto = session.get(Producto, producto_id)
    if not producto:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    
    producto.nombre = datos.nombre
    producto.precio = datos.precio
    producto.stock = datos.stock
    
    session.add(producto)
    session.commit()
    session.refresh(producto)
    return producto

@app.delete("/productos/{producto_id}")
def eliminar_producto(producto_id: int, session: Session = Depends(obtener_sesion)):
    producto = session.get(Producto, producto_id)
    if not producto:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    
    session.delete(producto)
    session.commit()
    return {"mensaje": f"Producto {producto_id} eliminado"}