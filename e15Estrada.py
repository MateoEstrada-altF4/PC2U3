#-----------------------------D E C O R A C I O N -----------------------
import pyfiglet                                                     #----
from colorama import init, Fore, Back, Style                        #----
from rich.console import Console                                    #----
init()                                                              #----
titulo = pyfiglet.figlet_format("mateo estrada ")                   #----
print(Fore.LIGHTCYAN_EX+ titulo + Style.RESET_ALL)                  #----
console = Console()                                                 #----
console.print(" \u001b[1m\033[36mPC2 - E J C 15🧑🏻‍💻\u001b[0m")  #----
#------------------------------------------------------------------------
#-------------------------------codificacion-----------------------------

class Alumno:
    # Constructor de la clase
    def __init__(self, nombre, nota1, nota2):
        self.nombre = nombre
        self.nota1 = nota1
        self.nota2 = nota2
    # Metodo para calcular promedio
    def mostrar_promedio(self):
        promedio = (self.nota1 + self.nota2) / 2
        return promedio
# Crear objeto
alumno1 = Alumno("Chiss", 90, 90)
# Mostrar promedio
print(Fore.CYAN, " 🗒️ Promedio:", alumno1.mostrar_promedio())

