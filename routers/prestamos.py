# routers/prestamos.py
from fastapi import APIRouter, HTTPException
from typing import List

from models import Prestamo
from db import prestamos_db, libros_db

router = APIRouter(prefix="/prestamos", tags=["Prestamos"])


# GET: obtener todos los préstamos
@router.get("/", response_model=List[Prestamo])
def get_prestamos():
    return prestamos_db


# GET: obtener un préstamo por id
@router.get("/{prestamo_id}", response_model=Prestamo)
def get_prestamo(prestamo_id: int):
    for prestamo in prestamos_db:
        if prestamo.id == prestamo_id:
            return prestamo
    raise HTTPException(status_code=404, detail="Loan not found")


# POST: crear un préstamo nuevo
@router.post("/", response_model=Prestamo, status_code=201)
def create_prestamo(prestamo: Prestamo):
    # Validar que no exista otro préstamo con el mismo id
    for p in prestamos_db:
        if p.id == prestamo.id:
            raise HTTPException(status_code=400, detail="Loan ID already exists")

    # Validar que el libro exista
    libro_existe = any(libro.id == prestamo.libro_id for libro in libros_db)
    if not libro_existe:
        raise HTTPException(status_code=400, detail="Book not found")

    prestamos_db.append(prestamo)
    return prestamo


# PUT: actualizar información de un préstamo
@router.put("/{prestamo_id}", response_model=Prestamo)
def update_prestamo(prestamo_id: int, updated_prestamo: Prestamo):
    # Validar que el libro del préstamo exista
    libro_existe = any(libro.id == updated_prestamo.libro_id for libro in libros_db)
    if not libro_existe:
        raise HTTPException(status_code=400, detail="Book not found")

    for index, prestamo in enumerate(prestamos_db):
        if prestamo.id == prestamo_id:
            prestamos_db[index] = updated_prestamo
            return updated_prestamo
    raise HTTPException(status_code=404, detail="Loan not found")


# DELETE: eliminar un préstamo
@router.delete("/{prestamo_id}", status_code=204)
def delete_prestamo(prestamo_id: int):
    for index, prestamo in enumerate(prestamos_db):
        if prestamo.id == prestamo_id:
            prestamos_db.pop(index)
            return
    raise HTTPException(status_code=404, detail="Loan not found")
