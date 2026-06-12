#-----------------------------D E C O R A C I O N -----------------------
import pyfiglet                                                     #----
from colorama import init, Fore, Back, Style                        #----
from rich.console import Console                                    #----
init()                                                              #----
titulo = pyfiglet.figlet_format("mateo estrada ")                   #----
print(Fore.LIGHTBLUE_EX+ titulo + Style.RESET_ALL)                  #----
console = Console()                                                 #----
console.print(" \u001b[1m\033[34mPC2 - E J C 9🧑🏻‍💻\u001b[0m")  #----
#------------------------------------------------------------------------
#-------------------------------codificacion-----------------------------

# Se crea una clase llamada Perro
# La clase es una plantilla para crear objetos de tipo Perro
class Perro:
    # Se define un metodo llamado ladra
    # Un metodo es una funcion que pertenece a una clase
    # self representa al objeto que ejecutara el metodo
    def ladrar(self):
        # Muestra en pantalla el sonido del perro
        print("\u001b[34mWufWuf🦮")

# Se crea un objeto llamado mi_perro
# a partir de la clase Perro
mi_perro = Perro()
# El objeto mi_perro ejecuta el metodo ladra()
# Al ejecutarse se mostrara el mensaje guau
mi_perro.ladrar()