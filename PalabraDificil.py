from Palabra import Palabra

class PalabraDificil(Palabra):
    def __init__(self, xpalabra:str, xdificultad:str, xcantidadLetras:int):
        super().__init__(xpalabra,xdificultad,xcantidadLetras)
        