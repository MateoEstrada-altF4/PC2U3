#-----------------------------D E C O R A C I O N -----------------------
import pyfiglet                                                     #----
from colorama import init, Fore, Back, Style                        #----
from rich.console import Console                                    #----
init()                                                              #----
titulo = pyfiglet.figlet_format("mateo estrada ")                   #----
print(Fore.LIGHTCYAN_EX+ titulo + Style.RESET_ALL)                  #----
console = Console()                                                 #----
console.print(" \u001b[1m\033[36mPC2 - E J C 8🧑🏻‍💻\u001b[0m")  #----
#------------------------------------------------------------------------
#-------------------------------codificacion-----------------------------

# Se crea una clase llamada Carro
# La clase servira como plantilla para crear objetos
class Carro:
    # Se crea un atributo clase llamado ruedas
    # Este atributo pertenece a la clase Carro
    # Todos los objetos creados a partir de esta clase
    # compartiran este mismo valor
    ruedas = 4
# Se muestra el valor del atributo de clase ruedas
# No es necesario crear un objeto para acceder a el
# Se accede directamente utilizando el nombre de la clase
print(Fore.CYAN, "🚘 r u e d a s🛞🛞  = ", Carro.ruedas)