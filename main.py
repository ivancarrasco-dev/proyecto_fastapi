from fastapi import FastAPI
from config.database import engine, Base
from routers import clientes, facturas, transacciones

# Crear las tablas físicamente en la base de datos al arrancar
Base.metadata.create_all(bind=engine)

# Instancia principal de FastAPI
app = FastAPI(
    title="Sistema de Gestión - Con Estructura",
    description="API funcional con estructura limpia para Clientes, Facturas y Transacciones"
)

# Registrar los routers independientes
app.include_router(clientes.router)
app.include_router(facturas.router)
app.include_router(transacciones.router)

@app.get("/")
def inicio():
    return {"message": "Servidor corriendo con estructura limpia. Entra a /docs para ver Swagger."}