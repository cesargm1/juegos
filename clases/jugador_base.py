from abc import ABC, abstractmethod

class JugadorBase(ABC):
    def __init__(self,racha, victorias, derrotas):
        self.racha = racha
        self.victorias = victorias
        self.derrotas = derrotas

        
    def set_racha(self, racha):
        self.racha = racha
    
    def set_victorias(self, victorias):
        self.victorias = victorias
    
    def set_derrotas(self, derrotas):
        self.derrotas = derrotas
    
    def get_racha(self):
       return self.racha
   
    def get_victorias(self):
     return self.victorias
   
    def get_derrotas(self):
       return self.derrotas
   
    

    @abstractmethod
    def elegir_jugada(self, elecion):
             raise NotImplementedError("Este método debe ser implementado por una subclase")
         
    def mostrarEstadisticas(self): 
       estadisticas = [
                      "racha: ", self.racha,
                      "victorias:", self.victorias,
                      "derrotas: ", self.derrotas,
                       ]
       return estadisticas