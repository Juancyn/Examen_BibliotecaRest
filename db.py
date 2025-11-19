# db.py
from typing import List
from models import Libro, Autor, Prestamo

# "Tablas" en memoria
autores_db: List[Autor] = []
libros_db: List[Libro] = []
prestamos_db: List[Prestamo] = []
