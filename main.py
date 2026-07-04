from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy import create_engine, Column, Integer, String, ForeignKey, Float
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session, relationship
from pydantic import BaseModel
from typing import List

# 1. CONFIGURACIÓN DE BASE DE DATOS (SQLite)
DATABASE_URL = "sqlite:///./app.db"
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# 2. MODELOS DE LA BASE DE DATOS (Relaciones BD)
class ClienteDB(Base):
    __tablename__ = "clientes"
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, index=True)
    email = Column(String, unique=True, index=True)
    telefono = Column(String)
    
    # Relación uno a muchos: Un cliente tiene muchas facturas
    facturas = relationship("FacturaDB", back_populates="cliente")

class FacturaDB(Base):
    __tablename__ = "facturas"
    id = Column(Integer, primary_key=True, index=True)
    numero = Column(String, unique=True, index=True)
    total = Column(Float)
    cliente_id = Column(Integer, ForeignKey("clientes.id"))
    
    cliente = relationship("ClienteDB", back_populates="facturas")
    # Relación uno a muchos: Una factura tiene muchas transacciones
    transacciones = relationship("TransaccionDB", back_populates="factura")

class TransaccionDB(Base):
    __tablename__ = "transacciones"
    id = Column(Integer, primary_key=True, index=True)
    metodo_pago = Column(String)
    monto = Column(Float)
    factura_id = Column(Integer, ForeignKey("facturas.id"))
    
    factura = relationship("FacturaDB", back_populates="transacciones")

# Crear las tablas físicamente al arrancar
Base.metadata.create_all(bind=engine)

# 3. ESQUEMAS PYDANTIC (Validación de datos)
class ClienteBase(BaseModel):
    nombre: str
    email: str
    telefono: str

class ClienteCreate(ClienteBase):
    pass

class ClienteResponse(ClienteBase):
    id: int
    class Config:
        from_attributes = True

# 4. INSTANCIA DE FASTAPI Y DEPENDENCIA DE LA BD
app = FastAPI(title="CRUD Clientes - Sin Estructura")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# 5. RUTAS DEL CRUD (Estado inicial: Solo Clientes)
@app.post("/clientes/", response_model=ClienteResponse)
def crear_cliente(cliente: ClienteCreate, db: Session = Depends(get_db)):
    db_cliente = ClienteDB(**cliente.model_dump())
    db.add(db_cliente)
    db.commit()
    db.refresh(db_cliente)
    return db_cliente

@app.get("/clientes/", response_model=List[ClienteResponse])
def listar_clientes(db: Session = Depends(get_db)):
    return db.query(ClienteDB).all()

@app.get("/clientes/{cliente_id}", response_model=ClienteResponse)
def obtener_cliente(cliente_id: int, db: Session = Depends(get_db)):
    cliente = db.query(ClienteDB).filter(ClienteDB.id == cliente_id).first()
    if not cliente:
        raise HTTPException(status_code=404, detail="Cliente no encontrado")
    return cliente

@app.put("/clientes/{cliente_id}", response_model=ClienteResponse)
def actualizar_cliente(cliente_id: int, cliente_actualizado: ClienteCreate, db: Session = Depends(get_db)):
    db_cliente = db.query(ClienteDB).filter(ClienteDB.id == cliente_id).first()
    if not db_cliente:
        raise HTTPException(status_code=404, detail="Cliente no encontrado")
    for key, value in cliente_actualizado.model_dump().items():
        setattr(db_cliente, key, value)
    db.commit()
    db.refresh(db_cliente)
    return db_cliente

@app.delete("/clientes/{cliente_id}")
def eliminar_cliente(cliente_id: int, db: Session = Depends(get_db)):
    db_cliente = db.query(ClienteDB).filter(ClienteDB.id == cliente_id).first()
    if not db_cliente:
        raise HTTPException(status_code=404, detail="Cliente no encontrado")
    db.delete(db_cliente)
    db.commit()
    return {"message": "Cliente eliminado correctamente"}