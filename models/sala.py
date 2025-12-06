class Sala:
    def __init__(self, filas=5, columnas=8):
        self.filas = filas
        self.columnas = columnas
        self.asientos = [[False]*columnas for _ in range(filas)]

    def ocupar_asientos(self, lista):
        for a in lista:
            f = ord(a[0].upper())-65
            c = int(a[1:])-1
            self.asientos[f][c] = True

    def liberar_asientos(self, lista):
        for a in lista:
            f = ord(a[0].upper())-65
            c = int(a[1:])-1
            self.asientos[f][c] = False

    def asientos_disponibles(self):
        res=[]
        for i in range(self.filas):
            for j in range(self.columnas):
                if not self.asientos[i][j]:
                    res.append(f"{chr(65+i)}{j+1}")
        return res
