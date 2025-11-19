# main.py
from fastapi import FastAPI

from routers.libros import router as libros_router
from routers.autores import router as autores_router
from routers.prestamos import router as prestamos_router

app = FastAPI(title="CRUD Biblioteca")

# Registrar routers (controllers REST)
app.include_router(autores_router)
app.include_router(libros_router)
app.include_router(prestamos_router)
