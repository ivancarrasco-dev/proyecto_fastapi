from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from config.database import get_db
from models.modelos import TransaccionDB
from schemas.esquemas import TransaccionCreate, TransaccionResponse

router = APIRouter(prefix="/transacciones", tags=["Transacciones"])

@router.post("/", response_model=TransaccionResponse)
def crear_transaccion(transaccion: TransaccionCreate, db: Session = Depends(get_db)):
    db_transaccion = TransaccionDB(**transaccion.model_dump())
    db.add(db_transaccion)
    db.commit()
    db.refresh(db_transaccion)
    return db_transaccion

@router.get("/", response_model=List[TransaccionResponse])
def listar_transacciones(db: Session = Depends(get_db)):
    return db.query(TransaccionDB).all()

@router.get("/{transaccion_id}", response_model=TransaccionResponse)
def obtener_transaccion(transaccion_id: int, db: Session = Depends(get_db)):
    transaccion = db.query(TransaccionDB).filter(TransaccionDB.id == transaccion_id).first()
    if not transaccion:
        raise HTTPException(status_code=404, detail="Transacción no encontrada")
    return transaccion

@router.put("/{transaccion_id}", response_model=TransaccionResponse)
def actualizar_transaccion(transaccion_id: int, transaccion_actualizada: TransaccionCreate, db: Session = Depends(get_db)):
    db_transaccion = db.query(TransaccionDB).filter(TransaccionDB.id == transaccion_id).first()
    if not db_transaccion:
        raise HTTPException(status_code=404, detail="Transacción no encontrada")
    for key, value in transaccion_actualizada.model_dump().items():
        setattr(db_transaccion, key, value)
    db.commit()
    db.refresh(db_transaccion)
    return db_transaccion

@router.delete("/{transaccion_id}")
def eliminar_transaccion(transaccion_id: int, db: Session = Depends(get_db)):
    db_transaccion = db.query(TransaccionDB).filter(TransaccionDB.id == transaccion_id).first()
    if not db_transaccion:
        raise HTTPException(status_code=404, detail="Transacción no encontrada")
    db.delete(db_transaccion)
    db.commit()
    return {"message": "Transacción eliminada correctamente"}