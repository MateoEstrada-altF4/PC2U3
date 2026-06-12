#-----------------------------D E C O R A C I O N -----------------------
import pyfiglet                                                     #----
from colorama import init, Fore, Back, Style                        #----
from rich.console import Console                                    #----
init()                                                              #----
titulo = pyfiglet.figlet_format("mateo estrada ")                   #----
print(Fore.LIGHTGREEN_EX+ titulo + Style.RESET_ALL)                  #----
console = Console()                                                 #----
console.print(" \u001b[1m\033[32mPC2 - E J C 1 4🧑🏻‍💻\u001b[0m")  #----
#------------------------------------------------------------------------
#-------------------------------codificacion-----------------------------

class CuentaBancaria:
    #Construscor de la clase
    def __init__(self, saldo):

        self.__saldo = saldo
    # metodo publico para depositar dinero
    def depositar (self, cantidad):
        self.__saldo += cantidad
        print(Fore.GREEN +" Deposito realizado correctamente 💱")
    def consultar_saldo(self):
        return self.__saldo
cuenta = CuentaBancaria(10000)
cuenta.depositar(5007)
# consultar saldo
print(Fore.LIGHTGREEN_EX + " 💰. Saldo actual: ", cuenta.consultar_saldo())


