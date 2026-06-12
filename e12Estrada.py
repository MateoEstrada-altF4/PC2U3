#-----------------------------D E C O R A C I O N -----------------------
import pyfiglet                                                     #----
from colorama import init, Fore, Back, Style                        #----
from rich.console import Console                                    #----
init()                                                              #----
titulo = pyfiglet.figlet_format("mateo estrada ")                   #----
print(Fore.LIGHTYELLOW_EX+ titulo + Style.RESET_ALL)                  #----
console = Console()                                                 #----
console.print(" \u001b[1m\033[33mPC2 - E J C 12🧑🏻‍💻\u001b[0m")  #----
#------------------------------------------------------------------------
#-------------------------------codificacion-----------------------------

# Se crea una clase Animal
class Animal:
    # Se define un metodo llamado sonido
    def sonido(self):
        #Retorna el texto "sonido generico"
        return "sonido generico"
# Se crea una clase llamada Perro
# Entre () se indica que perro hereda de animal
class Perro(Animal):
    # Se crea nuevamente el sonido metodo
    def sonido(self):
        #retorna el sonido especifico
        return "\u001b[33mGuau 🐶"
mi_perro = Perro()  # Se crea un objeto llamado mi_perro usando la clase
# Se ejecuta el metodo Sonido() del objeto
print(mi_perro.sonido())# Como perro tiene su propio metodo se ejecuta el de la clase perro