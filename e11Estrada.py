#-----------------------------D E C O R A C I O N -----------------------
import pyfiglet                                                     #----
from colorama import init, Fore, Back, Style                        #----
from rich.console import Console                                    #----
init()                                                              #----
titulo = pyfiglet.figlet_format("mateo estrada ")                   #----
print(Fore.LIGHTRED_EX+ titulo + Style.RESET_ALL)                  #----
console = Console()                                                 #----
console.print(" \u001b[1m\033[31mPC2 - E J C 11🧑🏻‍💻\u001b[0m")  #----
#------------------------------------------------------------------------
#-------------------------------codificacion-----------------------------

# Se crea una clase llamada CuentaBancaria
# Esta clase servirá como plantilla para crear objetos
# que representen cuentas bancarias
class CuentaBancaria:
    # Constructor de la clase
    def __init__(self, saldo): # Se crea un atributo privado llamado _saldo
        # Los dos guiones bajos indican encapsulamiento
        self.__saldo = saldo # el saldo queda protegido dentro del objeto
def mostrar_saldo (self):# Este metodo permitira visualizar el saldo almacenado
    print(self.__saldo)# Muestra el valor del atributo privado _saldo