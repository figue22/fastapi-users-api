# API de Gestión de Usuarios — FastAPI + JWT + PostgreSQL

API REST para gestión de usuarios con autenticación mediante JSON Web Tokens (JWT), documentación interactiva automática y base de datos PostgreSQL.

## 🚀 Demo en vivo

- Documentación interactiva (Swagger): [https://fastapi-users-api-x0v3.onrender.com/docs](https://fastapi-users-api-x0v3.onrender.com/docs)

## 🛠️ Tecnologías

- **FastAPI** — framework web
- **PostgreSQL** — base de datos relacional
- **SQLAlchemy** — ORM
- **Alembic** — migraciones de base de datos
- **JWT (python-jose)** — autenticación stateless
- **Passlib + bcrypt** — hashing seguro de contraseñas
- **Docker & Docker Compose** — contenedorización

## ✨ Funcionalidades

- Registro de usuarios con validación de datos
- Login con JWT (OAuth2 Password Flow)
- Contraseñas hasheadas con bcrypt (nunca en texto plano)
- Endpoints protegidos mediante autenticación por token
- Documentación automática con Swagger UI y ReDoc
- Migraciones versionadas de base de datos con Alembic

## 📦 Cómo correrlo localmente

```bash
git clone https://github.com/figue22/fastapi-users-api.git
cd fastapi-users-api
cp .env.example .env  
docker compose up --build
```

Luego abre `http://localhost:8000/docs`

## 🔑 Endpoints principales

| Método | Endpoint | Descripción | Requiere auth |
|---|---|---|---|
| POST | `/auth/register` | Registrar nuevo usuario | No |
| POST | `/auth/login` | Iniciar sesión (devuelve JWT) | No |
| GET | `/users/me` | Ver perfil propio | Sí |
| GET | `/users/` | Listar todos los usuarios | Sí |

## 📄 Licencia

MIT