# models.py
from pydantic import BaseModel


# ---------- TABLA AUTORES ----------
class Autor(BaseModel):
    id: int
    nombre: str
    nacionalidad: str | None = None


# ---------- TABLA LIBROS ----------
class Libro(BaseModel):
    id: int
    titulo: str
    autor_id: int  
    ano: int
    prestamo: bool = False  # True si está prestado


# ---------- TABLA PRESTAMOS ----------
class Prestamo(BaseModel):
    id: int
    libro_id: int  # FK lógica hacia Libro.id
    usuario: str  
    fecha_prestamo: str  
    devuelto: bool = False
