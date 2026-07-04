from typing import Optional, List
from sqlmodel import SQLModel, Field, Relationship

# Modelo de Cliente
class Cliente(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    nombre: str
    email: str
    telefono: str

    # Relación: Un cliente tiene muchas facturas
    facturas: List["Factura"] = Relationship(back_populates="cliente")

# Modelo de Factura
class Factura(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    cliente_id: int = Field(foreign_key="cliente.id")
    total: float = Field(default=0.0)

    # Relaciones
    cliente: Optional[Cliente] = Relationship(back_populates="facturas")
    transacciones: List["Transaccion"] = Relationship(back_populates="factura")

# Modelo de Transaccion
class Transaccion(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    factura_id: int = Field(foreign_key="factura.id")
    monto: float
    tipo: str

    # Relación
    factura: Optional[Factura] = Relationship(back_populates="transacciones")