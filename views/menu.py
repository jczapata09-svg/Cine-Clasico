from controllers.pelicula_controller import PeliculaController
from controllers.reserva_controller import ReservaController

class Menu:
    def __init__(self):
        self.pelicula_controller = PeliculaController()
        self.reserva_controller = ReservaController()
        self.cargar_peliculas()

    def cargar_peliculas(self):
        peliculas = [
            ("Volver al futuro 1", 116),
            ("Contacto sangriento", 85),
            ("Interestelar", 169),
            ("Kickboxer", 102),
            ("Rambo 1", 96),
            ("Duro de matar", 132)
        ]
        for titulo, duracion in peliculas:
            self.pelicula_controller.crear_pelicula(titulo, duracion)

    def mostrar_menu(self):
        while True:
            print("\n--- CINEMA CLAISICO ---")
            print("1. Películas")
            print("2. Crear reserva")
            print("3. Cancelar reserva")
            print("4. Salir")
            opcion = input("Elige una opción: ")

            if opcion == "1":
                self.listar_peliculas()
            elif opcion == "2":
                self.crear_reserva()
            elif opcion == "3":
                self.cancelar_reserva()
            elif opcion == "4":
                print("¡Cinema Clasico!")
                break
            else:
                print("Opción inválida.")

    def listar_peliculas(self):
        for idx, p in enumerate(self.pelicula_controller.listar_peliculas()):
            print(f"{idx}. {p}")

    def crear_reserva(self):
        nombre = input("Nombre del cliente: ")
        cliente = self.reserva_controller.obtener_o_crear_cliente(nombre)
        self.listar_peliculas()
        pid = int(input("Selecciona el índice de la película: "))
        funcion = self.pelicula_controller.obtener_funcion(pid)
        print("Asientos disponibles:", funcion.asientos_disponibles())
        asientos = input("Ingrese los asientos separados por coma (Ejemplo: A1,A2): ").split(",")
        try:
            reserva = self.reserva_controller.crear_reserva(cliente, funcion, asientos)
            print("Reserva creada con éxito:", reserva)
        except ValueError as e:
            print("Error al crear reserva:", e)

    def cancelar_reserva(self):
        nombre = input("Nombre del cliente: ")
        cliente = self.reserva_controller.obtener_o_crear_cliente(nombre)
        if not cliente.reservas:
            print("No tiene reservas.")
            return
        for idx, r in enumerate(cliente.reservas):
            print(f"{idx}. {r}")
        r_idx = int(input("Selecciona el índice de la reserva a cancelar: "))
        reserva = cliente.reservas[r_idx]
        self.reserva_controller.cancelar_reserva(reserva)
        print("Reserva cancelada con éxito.")
