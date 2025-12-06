class Pelicula:
    def __init__(self, titulo, duracion):
        self.titulo = titulo
        self.duracion = duracion
        self.funciones = []

    def __str__(self):
        return f"{self.titulo} ({self.duracion} min)"
