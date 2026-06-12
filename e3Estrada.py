#-----------------------------D E C O R A C I O N -----------------------
import pyfiglet                                                     #----
from colorama import init, Fore, Back, Style                        #----
from rich.console import Console                                    #----
init()                                                              #----
titulo = pyfiglet.figlet_format("mateo estrada ")                   #----
print(Fore.LIGHTWHITE_EX+ titulo + Style.RESET_ALL)                  #----
console = Console()                                                 #----
console.print(" \u001b[1m\033[37mPC2 - E J C 3🧑🏻‍💻\u001b[0m")  #----
#------------------------------------------------------------------------
#-------------------------------codificacion-----------------------------

# Fundamentos en Python
# Se crea una clase llamada Perro
# La clasees una plantilla para crear objetos de tipo Perro
class Perro:
    # Se define el constructor de la clase
    # Este metodo se ejecuta cuando se crea un objeto
    # self representa el objeto actual
    # nombre recibe el nombre de perro
    # raza recibe la raza del perro
    def __init__(self, nombre, raza):
        # Se crea el atributo nombre del objeto
        # self.nombre pertenece al objeto
        # se almacena el valor recibido en el parametro nombre
        self.nombre = nombre
        # Se crea el atributo raza del objeto
        # self.raza pertenece al objeto
        # se almacena el valor recibido en el parametro raza
        self.raza = raza