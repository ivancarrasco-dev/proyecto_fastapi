from pydantic import BaseModel
from typing import List, Optional

# --- ESQUEMAS DE TRANSACCIONES ---
class TransaccionBase(BaseModel):
    metodo_pago: str
    monto: float
    factura_id: int

class TransaccionCreate(TransaccionBase):
    pass

class TransaccionResponse(TransaccionBase):
    id: int
    class Config:
        from_attributes = True


# --- ESQUEMAS DE FACTURAS ---
class FacturaBase(BaseModel):
    numero: str
    total: float
    cliente_id: int

class FacturaCreate(FacturaBase):
    pass

class FacturaResponse(FacturaBase):
    id: int
    transacciones: List[TransaccionResponse] = []
    class Config:
        from_attributes = True


# --- ESQUEMAS DE CLIENTES ---
class ClienteBase(BaseModel):
    nombre: str
    email: str
    telefono: str

class ClienteCreate(ClienteBase):
    pass

class ClienteResponse(ClienteBase):
    id: int
    facturas: List[FacturaResponse] = []
    class Config:
        from_attributes = True