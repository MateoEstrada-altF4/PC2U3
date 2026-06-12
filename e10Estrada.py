#-----------------------------D E C O R A C I O N -----------------------
import pyfiglet                                                     #----
from colorama import init, Fore, Back, Style                        #----
from rich.console import Console                                    #----
init()                                                              #----
titulo = pyfiglet.figlet_format("mateo estrada ")                   #----
print(Fore.LIGHTMAGENTA_EX+ titulo + Style.RESET_ALL)                  #----
console = Console()                                                 #----
console.print(" \u001b[1m\033[35mPC2 - E J C 10🧑🏻‍💻\u001b[0m")  #----
#------------------------------------------------------------------------
#-------------------------------codificacion-----------------------------

# Se crea la clase llamada Persona
class Persona:
    # Se define un metodo llamado saludar
    # self representa al objeto que ejecuta el metodo
    # nombre es un parametro que recibira info
    # cuando sea llamado el metodo
    def saludar (self, nombre):
        # Se muestra un mensaje "salida de datos"
        # La f indica una f-string
        # Permite insertar el valor dela variable nombre dentro del texto
        print(Fore.LIGHTMAGENTA_EX + f" 👋 Hola, {nombre} 🦾")
# Se crea un objeto llamado p a partir de la Persona
p = Persona()
# El objeto p ejecuta el metodo saludar ()
# Se evia el valor "Mateo" como argumento
p.saludar("Profe Christian")

