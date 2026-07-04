# Proyecto FastAPI - Gestión de Clientes, Facturas y Transacciones (SENA)

Este proyecto es una API REST desarrollada con **FastAPI** y **SQLModel** (basado en SQLAlchemy y Pydantic) para cumplir con las actividades del programa de formación del SENA. El sistema implementa operaciones CRUD completas y relaciones entre tablas utilizando una base de datos relacional SQLite.

## 🚀 Características del Proyecto
* **CRUDs Completos:** Implementación de endpoints estructurados con métodos HTTP específicos (`POST`, `GET`, `PATCH`, `DELETE`).
* **Actualizaciones Parciales:** Migración de endpoints de actualización a `PATCH` para permitir modificaciones de datos parciales y eficientes.
* **Lógica Relacional Avanzada:** 
  * Al listar **Facturas**, se inyectan automáticamente los datos del cliente correspondiente.
  * Al listar **Clientes**, se recolectan y muestran todas las transacciones correspondientes vinculadas a través de sus facturas.
* **Validación Robusta:** Control de llaves foráneas para evitar que se creen facturas o transacciones apuntando a registros inexistentes.

---

## 📂 Estructura del Directorio
El proyecto mantiene la arquitectura limpia recomendada para el desarrollo en FastAPI:

```text
proyecto_fastapi/
│
├── app/
│   ├── config/
│   │   └── database.py        # Configuración del motor de la BD y dependencias de sesión
│   │
│   ├── models/
│   │   └── modelos.py         # Modelos de datos unificados de SQLModel y relaciones
│   │
│   └── routers/
│       ├── clientes.py        # Enrutador y endpoints para el módulo de Clientes
│       ├── facturas.py        # Enrutador y endpoints para el módulo de Facturas
│       └── transacciones.py   # Enrutador y endpoints para el módulo de Transacciones
│
├── main.py                    # Punto de entrada de la aplicación e inicialización
├── base_datos_clientes.sqlite3 # Archivo de base de datos relacional local (SQLite)
├── requirements.txt           # Dependencias del entorno de desarrollo
└── README.md                  # Documentación oficial del proyecto