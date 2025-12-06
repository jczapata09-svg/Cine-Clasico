from services.reserva_service import ReservaService

class ReservaController:
    def __init__(self):
        self.service = ReservaService()

    def obtener_o_crear_cliente(self, nombre):
        return self.service.obtener_o_crear_cliente(nombre)

    def crear_reserva(self, cliente, funcion, asientos):
        return self.service.crear_reserva(cliente, funcion, asientos)

    def cancelar_reserva(self, reserva):
        return self.service.cancelar_reserva(reserva)
