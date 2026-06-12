#-----------------------------D E C O R A C I O N -----------------------
import pyfiglet                                                     #----
from colorama import init, Fore, Back, Style                        #----
from rich.console import Console                                    #----
init()                                                              #----
titulo = pyfiglet.figlet_format("mateo estrada ")                   #----
print(Fore.LIGHTCYAN_EX+ titulo + Style.RESET_ALL)                  #----
console = Console()                                                 #----
console.print(" \u001b[1m\033[36mPC2 - E J C 16🧑🏻‍💻\u001b[0m")  #----
#------------------------------------------------------------------------
#-------------------------------codificacion-----------------------------
class CuentaBancaria:
    # Constructor de la clase. titular recibe el nombre del propietario de la cuenta.
    # saldo=0 indica que si no se envía un saldo, automáticamente iniciará con cero.
    def __init__(self, titular, saldo=0):

        self.titular = titular
        self.__saldo = saldo
    #Metodo para depositar dinero.
    def depositar(self, cantidad):
        # Suma la cantidad recibida al saldo actual.
        self.__saldo += cantidad
        # Muestra un mensaje confirmando el depósito.
        print(Fore.RESET + f"Depósito de {cantidad} realizado.")
    # Metodo para retirar dinero.
    def retirar(self, cantidad):
        # Verifica si existe saldo suficiente.
        if cantidad <= self.__saldo:
            # Resta la cantidad al saldo disponible.
            self.__saldo -= cantidad
            print(Fore.LIGHTCYAN_EX + f"Retiro de {cantidad} realizado.")
        else:
            print(Fore.LIGHTMAGENTA_EX +"Saldo insuficiente.")

    def mostrar_saldo(self):
        # Muestra el saldo disponible.
        print(Fore.YELLOW + f"Saldo disponible: {self.__saldo}")
cuenta = CuentaBancaria("Isaac", 800)# Se crea un objeto llamado cuenta.
cuenta.depositar(50)# Se deposita 50 al saldo.
cuenta.retirar(30)# Se retiran 30 del saldo.
cuenta.mostrar_saldo()# Se muestra el saldo final.
