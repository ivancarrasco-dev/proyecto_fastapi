from fastapi import APIRouter, HTTPException
from app.config.database import sesion_dependencia
from app.models.modelos import Transaccion, Factura
from sqlmodel import select

rutas_transacciones = APIRouter(prefix="/transacciones", tags=["Transacciones"])

@rutas_transacciones.post("/")
def crear_transaccion(transaccion: Transaccion, session: sesion_dependencia):
    factura = session.get(Factura, transaccion.factura_id)
    if not factura:
        raise HTTPException(status_code=404, detail="La factura especificada no existe")
    session.add(transaccion)
    session.commit()
    session.refresh(transaccion)
    return transaccion

@rutas_transacciones.get("/")
def listar_transacciones(session: sesion_dependencia):
    return session.exec(select(Transaccion)).all()

@rutas_transacciones.get("/{transaccion_id}")
def obtener_transaccion(transaccion_id: int, session: sesion_dependencia):
    t = session.get(Transaccion, transaccion_id)
    if not t:
        raise HTTPException(status_code=404, detail="La transacción no existe")
    return t

@rutas_transacciones.patch("/{transaccion_id}")
def actualizar_transaccion(transaccion_id: int, transaccion_actualizada: Transaccion, session: sesion_dependencia):
    transaccion_db = session.get(Transaccion, transaccion_id)
    if not transaccion_db:
        raise HTTPException(status_code=404, detail="La transacción no existe")
    
    if transaccion_actualizada.factura_id:
        factura = session.get(Factura, transaccion_actualizada.factura_id)
        if not factura:
            raise HTTPException(status_code=404, detail="La factura especificada no existe")
        transaccion_db.factura_id = transaccion_actualizada.factura_id
        
    if transaccion_actualizada.monto is not None: transaccion_db.monto = transaccion_actualizada.monto
    if transaccion_actualizada.tipo: transaccion_db.tipo = transaccion_actualizada.tipo
    
    session.add(transaccion_db)
    session.commit()
    session.refresh(transaccion_db)
    return transaccion_db

@rutas_transacciones.delete("/{transaccion_id}")
def eliminar_transaccion(transaccion_id: int, session: sesion_dependencia):
    transaccion_db = session.get(Transaccion, transaccion_id)
    if not transaccion_db:
        raise HTTPException(status_code=404, detail="La transacción no existe")
    session.delete(transaccion_db)
    session.commit()
    return {"mensaje": f"Transacción {transaccion_id} eliminada correctamente"}