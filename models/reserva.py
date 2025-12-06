class Reserva:
    PRECIO_ASIENTO = 9000 

    def __init__(self, cliente, funcion, asientos):
        self.cliente = cliente
        self.funcion = funcion
        self.asientos = asientos
        self.funcion.ocupar_asientos(asientos)

    def total(self):
        return len(self.asientos) * self.PRECIO_ASIENTO

    def __str__(self):
        return f"{self.cliente.nombre} - Función: {self.funcion.pelicula.titulo} - Asientos: {self.asientos} - Total: ${self.total():,} COP"
