from fastapi import APIRouter, HTTPException
from app.config.database import sesion_dependencia
from app.models.modelos import Cliente
from sqlmodel import select

rutas_clientes = APIRouter(prefix="/clientes", tags=["Clientes"])

# 1. Crear Cliente
@rutas_clientes.post("/")
def crear_cliente(cliente: Cliente, session: sesion_dependencia):
    session.add(cliente)
    session.commit()
    session.refresh(cliente)
    return cliente

# 2. Listar Clientes con sus transacciones correspondientes
@rutas_clientes.get("/")
def listar_clientes(session: sesion_dependencia):
    clientes = session.exec(select(Cliente)).all()
    resultado = []
    
    for c in clientes:
        # Buscamos todas las transacciones vinculadas a las facturas de este cliente
        lista_transacciones = []
        for factura in c.facturas:
            for t in factura.transacciones:
                lista_transacciones.append({
                    "transaccion_id": t.id,
                    "factura_id": t.factura_id,
                    "monto": t.monto,
                    "tipo": t.tipo
                })
        
        resultado.append({
            "id": c.id,
            "nombre": c.nombre,
            "email": c.email,
            "telefono": c.telefono,
            "transacciones_correspondientes": lista_transacciones
        })
    return resultado

# 3. Obtener un Cliente por ID
@rutas_clientes.get("/{cliente_id}")
def obtener_cliente(cliente_id: int, session: sesion_dependencia):
    c = session.get(Cliente, cliente_id)
    if not c:
        raise HTTPException(status_code=404, detail="El cliente no existe")
        
    lista_transacciones = []
    for factura in c.facturas:
        for t in factura.transacciones:
            lista_transacciones.append({
                "transaccion_id": t.id,
                "factura_id": t.factura_id,
                "monto": t.monto,
                "tipo": t.tipo
            })
            
    return {
        "id": c.id,
        "nombre": c.nombre,
        "email": c.email,
        "telefono": c.telefono,
        "transacciones_correspondientes": lista_transacciones
    }

# 4. Actualizar Cliente Parcial (PATCH)
@rutas_clientes.patch("/{cliente_id}")
def actualizar_cliente(cliente_id: int, cliente_actualizado: Cliente, session: sesion_dependencia):
    cliente_db = session.get(Cliente, cliente_id)
    if not cliente_db:
        raise HTTPException(status_code=404, detail="El cliente no existe")
    
    if cliente_actualizado.nombre: cliente_db.nombre = cliente_actualizado.nombre
    if cliente_actualizado.email: cliente_db.email = cliente_actualizado.email
    if cliente_actualizado.telefono: cliente_db.telefono = cliente_actualizado.telefono
    
    session.add(cliente_db)
    session.commit()
    session.refresh(cliente_db)
    return cliente_db

# 5. Eliminar Cliente
@rutas_clientes.delete("/{cliente_id}")
def eliminar_cliente(cliente_id: int, session: sesion_dependencia):
    cliente_db = session.get(Cliente, cliente_id)
    if not cliente_db:
        raise HTTPException(status_code=404, detail="El cliente no existe")
    session.delete(cliente_db)
    session.commit()
    return {"mensaje": f"Cliente {cliente_id} eliminado correctamente"}