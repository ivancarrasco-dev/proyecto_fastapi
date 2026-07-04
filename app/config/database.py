from typing import Annotated
from fastapi import Depends
from sqlmodel import SQLModel, Session, create_engine

# Nombre de la base de datos como la define el profe
nombre_base_de_datos = "base_datos_clientes.sqlite3"
URL_base_de_datos = f"sqlite:///{nombre_base_de_datos}"

# Creación del motor
motor_base_de_datos = create_engine(URL_base_de_datos, connect_args={"check_same_thread": False})

# Método para crear las tablas físicamente
def crear_tablas():
    SQLModel.metadata.create_all(motor_base_de_datos)

# Método para administrar la sesión (el yield que pausa la ejecución)
def obtener_sesion():
    with Session(motor_base_de_datos) as mi_sesion:
        yield mi_sesion

# Registro de la dependencia con Annotated y Depends
sesion_dependencia = Annotated[Session, Depends(obtener_sesion)]