from fastapi import FastAPI
from app.routers import auth, users
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="API de Autenticación y Gestión de Usuarios",
    description="API REST con autenticacion JWT y PostgreSQL",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(users.router)

@app.get("/")
def root():
    return {"message": "Bienvenido a la API de Autenticación y Gestión de Usuarios"}

