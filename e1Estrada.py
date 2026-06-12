#-----------------------------D E C O R A C I O N -----------------------
import pyfiglet                                                     #----
from colorama import init, Fore, Back, Style                        #----
from rich.console import Console                                    #----
init()                                                              #----
titulo = pyfiglet.figlet_format("mateo estrada ")                   #----
print(Fore.LIGHTCYAN_EX+ titulo + Style.RESET_ALL)                  #----
console = Console()                                                 #----
console.print(" \u001b[1m\033[36mPC1 - E J C 1🧑🏻‍💻\u001b[0m")  #----
#------------------------------------------------------------------------
#-------------------------------codificacion-----------------------------
# Fundamentos de POO en python
# Se crea una clase llamada "Carro"
class Carro:

    # Constructor de la clase
    # Se ejecuta automaticamente al crear un objeto
    def __init__(self, marca, modelo):

        # Se crea el atributo marca y se guarda el valor recibido
        self.marca = marca
        # Se crea el atributo modelo y se guarda en el parametro
        self.modelo = modelo

# Se crea un objeto llamado mi_carro
# La marca sera "Honda" y el modelo sera "Ferrari"
mi_carro = Carro("Honda", "Ferrari")

# Se imprime el atributo marca del objeto mi_carro
print(Fore.BLUE , "🚖" , mi_carro.marca)
# Se imprime el atributo modelo del objeto mi_carro
print(Fore.BLUE , "🚘" ,mi_carro.modelo)