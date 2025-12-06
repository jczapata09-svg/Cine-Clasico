from models.reserva import Reserva

class Cliente:
    def __init__(self, nombre):
        self.nombre = nombre
        self.reservas = []

class ReservaService:
    def __init__(self):
        self.clientes = []

    def obtener_o_crear_cliente(self, nombre):
        for c in self.clientes:
            if c.nombre == nombre:
                return c
        c = Cliente(nombre)
        self.clientes.append(c)
        return c

    def crear_reserva(self, cliente, funcion, asientos):
        disponibles = funcion.asientos_disponibles()
        if all(a in disponibles for a in asientos):
            reserva = Reserva(cliente, funcion, asientos)
            cliente.reservas.append(reserva)
            return reserva
        else:
            raise ValueError("Uno o más asientos no están disponibles")

    def cancelar_reserva(self, reserva):
        reserva.funcion.liberar_asientos(reserva.asientos)
        reserva.cliente.reservas.remove(reserva)
