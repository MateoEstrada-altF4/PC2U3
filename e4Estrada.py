#-----------------------------D E C O R A C I O N -----------------------
import pyfiglet                                                     #----
from colorama import init, Fore, Back, Style                        #----
from rich.console import Console                                    #----
init()                                                              #----
titulo = pyfiglet.figlet_format("mateo estrada ")                   #----
print(Fore.LIGHTCYAN_EX+ titulo + Style.RESET_ALL)                  #----
console = Console()                                                 #----
console.print(" \u001b[1m\033[36mPC2 - E J C 4🧑🏻‍💻\u001b[0m")  #----
#------------------------------------------------------------------------
#-------------------------------codificacion-----------------------------

# Fundamentos de POO
# Metodos
# Se crea una clase llamada Perro
class Perro:
    # Se crea un metodo llamado ladrar
    # Un metodo es una funcion que esta dentro de una clase
    # self representa al objeto que se ejecutara el metodo
    def ladrar(self):
        # Esta instruccion muestra el mensaje
        # En este caso representa el sonido que hace el perro
        print("Guau")