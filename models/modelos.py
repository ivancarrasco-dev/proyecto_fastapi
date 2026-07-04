from sqlalchemy import Column, Integer, String, ForeignKey, Float
from sqlalchemy.orm import relationship
from config.database import Base

class ClienteDB(Base):
    __tablename__ = "clientes"
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, index=True)
    email = Column(String, unique=True, index=True)
    telefono = Column(String)
    
    # Un cliente tiene muchas facturas
    facturas = relationship("FacturaDB", back_populates="cliente")

class FacturaDB(Base):
    __tablename__ = "facturas"
    id = Column(Integer, primary_key=True, index=True)
    numero = Column(String, unique=True, index=True)
    total = Column(Float)
    cliente_id = Column(Integer, ForeignKey("clientes.id"))
    
    cliente = relationship("ClienteDB", back_populates="facturas")
    # Una factura tiene muchas transacciones
    transacciones = relationship("TransaccionDB", back_populates="factura")

class TransaccionDB(Base):
    __tablename__ = "transacciones"
    id = Column(Integer, primary_key=True, index=True)
    metodo_pago = Column(String)
    monto = Column(Float)
    factura_id = Column(Integer, ForeignKey("facturas.id"))
    
    factura = relationship("FacturaDB", back_populates="transacciones")