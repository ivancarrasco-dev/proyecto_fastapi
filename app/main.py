from fastapi import FastAPI
from app.config.database import crear_tablas
from app.routers.clientes import rutas_clientes
from app.routers.facturas import rutas_facturas
from app.routers.transacciones import rutas_transacciones

# Inicializamos la aplicación principal
app = FastAPI(title="Proyecto FastAPI - SENA")

# Evento de inicio para crear la base de datos y sus tablas automáticamente
@app.on_event("startup")
def al_iniciar():
    crear_tablas()

# Registramos cada enrutador modularizado en la app central
app.include_router(rutas_clientes)
app.include_router(rutas_facturas)
app.include_router(rutas_transacciones)

