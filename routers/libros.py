from fastapi import APIRouter, HTTPException
from typing import List

from models import Libro
from db import libros_db, autores_db

router = APIRouter(prefix="/libros", tags=["Libros"])


# GET: obtener todos los libros
@router.get("/", response_model=List[Libro])
def get_books():
    return libros_db


# GET: obtener un libro por id
@router.get("/{book_id}", response_model=Libro)
def get_book(book_id: int):
    for book in libros_db:
        if book.id == book_id:
            return book
    raise HTTPException(status_code=404, detail="Book not found")


# POST: crear un libro nuevo
@router.post("/", response_model=Libro, status_code=201)
def create_book(book: Libro):
    # Validar que no exista otro libro con el mismo id
    for b in libros_db:
        if b.id == book.id:
            raise HTTPException(status_code=400, detail="Book ID already exists")

    # Validar que exista el autor
    autor_existe = any(autor.id == book.autor_id for autor in autores_db)
    if not autor_existe:
        raise HTTPException(status_code=400, detail="Author not found")

    libros_db.append(book)
    return book


# PUT: actualizar información de un libro
@router.put("/{book_id}", response_model=Libro)
def update_book(book_id: int, updated_book: Libro):
    for index, book in enumerate(libros_db):
        if book.id == book_id:

            # Validar autor del libro actualizado
            autor_existe = any(autor.id == updated_book.autor_id for autor in autores_db)
            if not autor_existe:
                raise HTTPException(status_code=400, detail="Author not found")

            libros_db[index] = updated_book
            return updated_book

    raise HTTPException(status_code=404, detail="Book not found")


# DELETE: eliminar un libro
@router.delete("/{book_id}", status_code=204)
def delete_book(book_id: int):
    for index, book in enumerate(libros_db):
        if book.id == book_id:
            libros_db.pop(index)
            return
    raise HTTPException(status_code=404, detail="Book not found")
