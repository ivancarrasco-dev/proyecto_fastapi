from fastapi import APIRouter, HTTPException
from app.config.database import sesion_dependencia
from app.models.modelos import Factura, Cliente
from sqlmodel import select

rutas_facturas = APIRouter(prefix="/facturas", tags=["Facturas"])

# 1. Crear Factura
@rutas_facturas.post("/")
def crear_factura(factura: Factura, session: sesion_dependencia):
    cliente = session.get(Cliente, factura.cliente_id)
    if not cliente:
        raise HTTPException(status_code=404, detail="El cliente especificado no existe")
    session.add(factura)
    session.commit()
    session.refresh(factura)
    return factura

# 2. Listar Facturas incluyendo los datos de su Cliente correspondiente
@rutas_facturas.get("/")
def listar_facturas(session: sesion_dependencia):
    facturas = session.exec(select(Factura)).all()
    resultado = []
    
    for f in facturas:
        # Extraemos los datos del objeto cliente asociado a esta factura
        datos_cliente = None
        if f.cliente:
            datos_cliente = {
                "id": f.cliente.id,
                "nombre": f.cliente.nombre,
                "email": f.cliente.email,
                "telefono": f.cliente.telefono
            }
            
        resultado.append({
            "id": f.id,
            "cliente_id": f.cliente_id,
            "total": f.total,
            "cliente_correspondiente": datos_cliente
        })
    return resultado

# 3. Obtener una Factura por ID (también con sus datos de cliente)
@rutas_facturas.get("/{factura_id}")
def obtener_factura(factura_id: int, session: sesion_dependencia):
    f = session.get(Factura, factura_id)
    if not f:
        raise HTTPException(status_code=404, detail="La factura no existe")
        
    datos_cliente = None
    if f.cliente:
        datos_cliente = {
            "id": f.cliente.id,
            "nombre": f.cliente.nombre,
            "email": f.cliente.email,
            "telefono": f.cliente.telefono
        }
        
    return {
        "id": f.id,
        "cliente_id": f.cliente_id,
        "total": f.total,
        "cliente_correspondiente": datos_cliente
    }

# 4. Actualizar Factura Parcial (PATCH)
@rutas_facturas.patch("/{factura_id}")
def actualizar_factura(factura_id: int, factura_actualizada: Factura, session: sesion_dependencia):
    factura_db = session.get(Factura, factura_id)
    if not factura_db:
        raise HTTPException(status_code=404, detail="La factura no existe")
    
    if factura_actualizada.cliente_id:
        cliente = session.get(Cliente, factura_actualizada.cliente_id)
        if not cliente:
            raise HTTPException(status_code=404, detail="El cliente especificado no existe")
        factura_db.cliente_id = factura_actualizada.cliente_id
        
    if factura_actualizada.total is not None: 
        factura_db.total = factura_actualizada.total
    
    session.add(factura_db)
    session.commit()
    session.refresh(factura_db)
    return factura_db

# 5. Eliminar Factura
@rutas_facturas.delete("/{factura_id}")
def eliminar_factura(factura_id: int, session: sesion_dependencia):
    factura_db = session.get(Factura, factura_id)
    if not factura_db:
        raise HTTPException(status_code=404, detail="La factura no existe")
    session.delete(factura_db)
    session.commit()
    return {"mensaje": f"Factura {factura_id} eliminada correctamente"}