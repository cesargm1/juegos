from abc import ABC, abstractmethod

class JuegoBase(ABC):
    def __init__(self, nombre, descripcion):
        self.nombre = nombre
        self.descripcion = descripcion

    def set_nombre(self, nombre):
        self.nombre = nombre

    def set_descripcion(self, descripcion):
        self.descripcion = descripcion

    @abstractmethod
    def iniciar(self):
        """Este método debe ser implementado en las subclases."""
        pass

    def infoGame(self):
        info = [
            "nombre: ", self.nombre,
            "descripcion: ", self.descripcion
        ]
        return info
