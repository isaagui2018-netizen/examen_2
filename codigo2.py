class Persona:
    def _init_(self, nombre, nif, fecha_nac):
        self.nombre = nombre
        self.nif = nif
        self.fecha_nac = fecha_nac

class Jugador(Persona):
    def _init_(self, nombre, nif, fecha_nac, num_fed):
        super()._init_(nombre, nif, fecha_nac)
        self.num_fed = num_fed