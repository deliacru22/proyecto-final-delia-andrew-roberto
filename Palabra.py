class Palabra:
    def __init__(self, xpalabra:str, xdificultad:str, xcantidadLetras:int):
        self.palabra=xpalabra
        self.dificultad=xdificultad
        self.cantidadLetras=xcantidadLetras
    
    #gets y sets
    
    def get_palabra (self) -> str :
        return self.palabra
    
    def set_palabra (self,xpalabra : str) :
        if len(xpalabra.strip())>0:
            self.palabra=xpalabra
        else :
            print('El campo de palabra no puede estar vacío')
        
    def get_dificultad (self) -> str :
        return self.dificultad
    
    def set_dificultad (self,xdificultad : str) :
        if len(xdificultad.strip())>0:
            self.dificultad=xdificultad
            if self.dificultad=='facil':
                self.__class__=PalabraFacil
            if self.dificultad=='intermedio':
                self.__class__=PalabraIntermedio
            if self.dificultad=='dificil':
                self.__class__=PalabraDificil
            else:
                print('Dato inválido')
        else :
            print('El campo de dificultad no puede estar vacío')
            
    def get_cantidadLetras (self) -> int :
        return self.cantidadLetras
    
    def set_cantidadLetras (self,xcantidadLetras : int) :
        if xcantidadLetras>=0 :
            self.cantidadLetras=xcantidadLetras
        else:
            print('La cantidad de letras no puede ser negativa')
    
    def get_cantidadLetras2(self) -> int:
        return self.cantidadLetras
            
    def set_cantidadLetras2 (self):
        self.cantidadLetras=len(self.palabra)
    
        