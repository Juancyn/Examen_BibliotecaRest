# routers/autores.py
from fastapi import APIRouter, HTTPException
from typing import List

from models import Autor
from db import autores_db

router = APIRouter(prefix="/autores", tags=["Autores"])


# GET: obtener todos los autores
@router.get("/", response_model=List[Autor])
def get_authors():
    return autores_db


# GET: obtener un autor por id
@router.get("/{autor_id}", response_model=Autor)
def get_author(autor_id: int):
    for autor in autores_db:
        if autor.id == autor_id:
            return autor
    raise HTTPException(status_code=404, detail="Author not found")


# POST: crear un autor nuevo
@router.post("/", response_model=Autor, status_code=201)
def create_author(autor: Autor):
    for a in autores_db:
        if a.id == autor.id:
            raise HTTPException(status_code=400, detail="Author ID already exists")
    autores_db.append(autor)
    return autor


# PUT: actualizar información de un autor
@router.put("/{autor_id}", response_model=Autor)
def update_author(autor_id: int, updated_autor: Autor):
    for index, autor in enumerate(autores_db):
        if autor.id == autor_id:
            autores_db[index] = updated_autor
            return updated_autor
    raise HTTPException(status_code=404, detail="Author not found")


# DELETE: eliminar un autor
@router.delete("/{autor_id}", status_code=204)
def delete_author(autor_id: int):
    for index, autor in enumerate(autores_db):
        if autor.id == autor_id:
            autores_db.pop(index)
            return
    raise HTTPException(status_code=404, detail="Author not found")
