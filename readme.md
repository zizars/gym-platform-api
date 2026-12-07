# 🏋️ Gym Platform API

Backend robusto desarrollado en **Python** con **FastAPI** para la administración de gimnasios, venta de suscripciones, asignación de planes mensuales personalizados y visualización de entrenamientos guiados con material multimedia.

---

## 🚀 Características Principales

* **Autenticación y Autorización:** Registro y login seguro mediante tokens JWT y hashing con Passlib (`bcrypt`).
* **Control de Acceso Basado en Roles (RBAC):**
  * `client`: Consulta catálogo, adquiere suscripciones, completa cuestionario fitness y ve entrenamientos.
  * `trainer`: Crea rutinas, planes alimenticios, sube fotos/videos y da seguimiento a clientes.
  * `admin`: Control general del sistema y métricas.
* **Cuestionario Inicial (Onboarding):** Captura de nivel (principiante, intermedio, avanzado), objetivos, peso, altura y lesiones previas.
* **Gestión de Planes:** Suscripciones mensuales segmentadas por categoría (rutina, dieta, asesoría online) y nivel (normal, premium).
* **Documentación Interactiva Automática:** Swagger UI y ReDoc integrados sin configuración extra.

---

## 🛠️ Stack Tecnológico

| Herramienta | Propósito |
|---|---|
| **Python 3.10+** | Lenguaje principal |
| **FastAPI** | Framework web asíncrono y de alto rendimiento |
| **Uvicorn** | Servidor ASGI para desarrollo y producción |
| **SQLAlchemy 2.0** | ORM para mapeo de entidades de base de datos |
| **Pydantic v2** | Validación de tipos y serialización de esquemas |
| **SQLite / PostgreSQL** | Motores de persistencia relacional |
| **Alembic** | Control de versiones y migraciones de esquemas |

---

## 📁 Estructura del Proyecto

```text
gym_api/
├── app/
│   ├── api/                 # Capa de transporte y endpoints HTTP
│   │   ├── deps.py          # Dependencias (sesión DB, usuario actual)
│   │   └── v1/
│   │       ├── api.py       # Enrutador V1
│   │       └── endpoints/   # Rutas (auth, users, plans, subscriptions)
│   ├── core/                # Configuración global y seguridad (JWT, hashing)
│   ├── db/                  # Motor de DB, modelos base y sesiones
│   ├── models/              # Modelos de base de datos (SQLAlchemy)
│   ├── schemas/             # Esquemas de entrada y salida (Pydantic)
│   └── main.py              # Instancia principal de la API
├── .env.example             # Plantilla de variables de entorno
├── requirements.txt         # Dependencias del proyecto
└── README.md