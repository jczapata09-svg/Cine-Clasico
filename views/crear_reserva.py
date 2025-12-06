def crear_reserva(self):
    nombre = input("Nombre del cliente: ")
    cliente = self.reserva_controller.obtener_o_crear_cliente(nombre)
    self.listar_peliculas()
    pid = int(input("Selecciona el índice de la película: "))
    funcion = self.pelicula_controller.obtener_funcion(pid)
    print("Asientos disponibles:", funcion.asientos_disponibles())
    asientos = input("Ingrese los asientos separados por coma (ej: A1,A2): ").split(",")
    try:
        reserva = self.reserva_controller.crear_reserva(cliente, funcion, asientos)
        hora_str = reserva.funcion.fecha_hora.strftime("%H:%M") # ahi nos muestralo la hora de la funcion
        print("\n--- RESUMEN DE LA RESERVA ---")
        print(f"Pelicula: {reserva.funcion.pelicula.titulo}")
        print(f"Asientos: {', '.join(reserva.asientos)}")
        print(f"Hora de la función: {hora_str}")
        print(f"Precio total: ${reserva.total():,} COP")
        print("----------------------------\n")
    except ValueError as e:
        print("Error al crear reserva:", e)
