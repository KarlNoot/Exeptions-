from exceptions.perro_error import PerroError
from exceptions.perro_edad_error import PerroEdadError

class Perro:
    def __init__(self,nombre: str, color: str, onomatopeya: str, edad :int):
        self.nombre = nombre
        self.color = color
        self.onomatopeya = onomatopeya
        self.edad = edad

    def saludar(self)-> str:
        if self.onomatopeya != 'guau':
            raise PerroError("Este perro está haciendo un sonido muy raro. No parece perro")
        if self.edad > 20:
            raise PerroEdadError("Tu perro esta muy viejo, cuidalo bien")

        
        return f"Hola. {self.nombre}, mucho gusto"