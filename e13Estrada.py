#-----------------------------D E C O R A C I O N -----------------------
import pyfiglet                                                     #----
from colorama import init, Fore, Back, Style                        #----
from rich.console import Console                                    #----
init()                                                              #----
titulo = pyfiglet.figlet_format("mateo estrada ")                   #----
print(Fore.LIGHTYELLOW_EX+ titulo + Style.RESET_ALL)                  #----
console = Console()                                                 #----
console.print(" \u001b[1m\033[33mPC2 - E J C 13🧑🏻‍💻\u001b[0m")  #----
#------------------------------------------------------------------------
#-------------------------------codificacion-----------------------------

class Perro:
    # Se crea el sonido metodo
    def sonido(self):
        #retorna el sonido especifico
        return "\u001b[33mGuau 🐶"
class Gato:
    # Metodo sonido
    def sonido(self):
        return "Miau 🐈‍⬛"
# Se crea una lista llamada animales
animales = [Perro(), Gato()]
# Se recorre cada objeto almacenado en la lista
for animal  in animales:
    print(animal.sonido())