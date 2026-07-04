from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from config.database import get_db
from models.modelos import FacturaDB
from schemas.esquemas import FacturaCreate, FacturaResponse

router = APIRouter(prefix="/facturas", tags=["Facturas"])

@router.post("/", response_model=FacturaResponse)
def crear_factura(factura: FacturaCreate, db: Session = Depends(get_db)):
    db_factura = FacturaDB(**factura.model_dump())
    db.add(db_factura)
    db.commit()
    db.refresh(db_factura)
    return db_factura

@router.get("/", response_model=List[FacturaResponse])
def listar_facturas(db: Session = Depends(get_db)):
    return db.query(FacturaDB).all()

@router.get("/{factura_id}", response_model=FacturaResponse)
def obtener_factura(factura_id: int, db: Session = Depends(get_db)):
    factura = db.query(FacturaDB).filter(FacturaDB.id == factura_id).first()
    if not factura:
        raise HTTPException(status_code=404, detail="Factura no encontrada")
    return factura

@router.put("/{factura_id}", response_model=FacturaResponse)
def actualizar_factura(factura_id: int, factura_actualizada: FacturaCreate, db: Session = Depends(get_db)):
    db_factura = db.query(FacturaDB).filter(FacturaDB.id == factura_id).first()
    if not db_factura:
        raise HTTPException(status_code=404, detail="Factura no encontrada")
    for key, value in factura_actualizada.model_dump().items():
        setattr(db_factura, key, value)
    db.commit()
    db.refresh(db_factura)
    return db_factura

@router.delete("/{factura_id}")
def eliminar_factura(factura_id: int, db: Session = Depends(get_db)):
    db_factura = db.query(FacturaDB).filter(FacturaDB.id == factura_id).first()
    if not db_factura:
        raise HTTPException(status_code=404, detail="Factura no encontrada")
    db.delete(db_factura)
    db.commit()
    return {"message": "Factura eliminada correctamente"}