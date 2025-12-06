from models.sala import Sala

class Funcion:
    def __init__(self, pelicula, sala_num, fecha_hora, filas=5, columnas=8):
        self.pelicula = pelicula
        self.sala_num = sala_num
        self.fecha_hora = fecha_hora
        self.sala = Sala(filas,columnas)
        self.asientos = self.sala

    def asientos_disponibles(self):
        return self.sala.asientos_disponibles()

    def ocupar_asientos(self, lista):
        self.sala.ocupar_asientos(lista)

    def liberar_asientos(self, lista):
        self.sala.liberar_asientos(lista)

    def __str__(self):
        return f"Sala {self.sala_num} - {self.fecha_hora} - {self.pelicula.titulo}"
