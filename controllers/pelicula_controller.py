from models.pelicula import Pelicula
from models.funcion import Funcion

class PeliculaController:
    def __init__(self):
        self.peliculas = []

    def crear_pelicula(self, titulo, duracion):
        p = Pelicula(titulo, duracion)
        from datetime import datetime
        f = Funcion(p, sala_num=1, fecha_hora=datetime.now())
        p.funciones.append(f)
        self.peliculas.append(p)
        return p

    def listar_peliculas(self):
        return self.peliculas

    def obtener_funcion(self, pid):
        if 0 <= pid < len(self.peliculas):
            return self.peliculas[pid].funciones[0]  #  es solo una función por película
        return None
