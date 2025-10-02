from fastapi import FastAPI
from app.core.database import Base, engine
from app.routers import users

# Crear tablas en la DB
Base.metadata.create_all(bind=engine)

app = FastAPI(title="FastAPI Proyecto estilo Laravel 🚀")

# Incluir routers
app.include_router(users.router)
