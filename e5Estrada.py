#-----------------------------D E C O R A C I O N -----------------------
import pyfiglet                                                     #----
from colorama import init, Fore, Back, Style                        #----
from rich.console import Console                                    #----
init()                                                              #----
titulo = pyfiglet.figlet_format("mateo estrada ")                   #----
print(Fore.LIGHTCYAN_EX+ titulo + Style.RESET_ALL)                  #----
console = Console()                                                 #----
console.print(" \u001b[1m\033[36mPC2 - E J C 5🧑🏻‍💻\u001b[0m")  #----
#------------------------------------------------------------------------
#-------------------------------codificacion-----------------------------

# NombreClase debe reemplazarse por el nombre que deseamos dar a la clase
class NombreClase:
    # Se define el metodo constructor
    # __init__ se ejecuta al crear un objeto
    # self representa al objeto actual
    # atributo1 y 2 son parametros que recibira el constructor
    def __init__ (self, atributo1, atributo2):
        # Se crea el atributo 1 dentro del objeto
        # Se almacena el valor recibido en el parametro atributo 1
        self.atributo1 = atributo1
        # Se crea el atributo 2 dentro del objeto
        # Se almacena el valor recibido en el parametro atributo 2
        self.atributo2 = atributo2


