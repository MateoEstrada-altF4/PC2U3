#-----------------------------D E C O R A C I O N -----------------------
import pyfiglet                                                     #----
from colorama import init, Fore, Back, Style                        #----
from rich.console import Console                                    #----
init()                                                              #----
titulo = pyfiglet.figlet_format("mateo estrada ")                   #----
print(Fore.LIGHTCYAN_EX+ titulo + Style.RESET_ALL)                  #----
console = Console()                                                 #----
console.print(" \u001b[1m\033[36mPC2 - E J C 7🧑🏻‍💻\u001b[0m")  #----
#------------------------------------------------------------------------
#-------------------------------codificacion-----------------------------

# La clase sirve como plantilla para crear objetos
class Carro:
    # Se define el constructor de la clase
    # Este metodo se ejecuta cuando se crea un objeto
    # self representa el objeto actual
    # color es un dato que recibira el objeto
    def __init__(self, color):
        # Se crea un atributo de instancia llamado color
        # El atributo pertenece unicamente al objeto que se esta creando
        # Se almacena el valor recibido en el parametro
        self.color = color



        