#-----------------------------D E C O R A C I O N -----------------------
import pyfiglet                                                     #----
from colorama import init, Fore, Back, Style                        #----
from rich.console import Console                                    #----
init()                                                              #----
titulo = pyfiglet.figlet_format("mateo estrada ")                   #----
print(Fore.LIGHTRED_EX+ titulo + Style.RESET_ALL)                  #----
console = Console()                                                 #----
console.print(" \u001b[1m\033[31mPC2 - E J C 6🧑🏻‍💻\u001b[0m")  #----
#------------------------------------------------------------------------
#-------------------------------codificacion-----------------------------

# Se crea una clase llamada persona
# La clase sirve como plantilla para crear objetos de tipo Persona
class Persona:
    # Se define el metodo constructor
    # Este metodose ejecuta al crear un objeto
    # self representa elobjeto actual
    # nombre y edad son datos que recibira el objeto
    def __init__(self, nombre, edad):
        # Se crea el atributo nombre dentro del objeto
        # Se almacena el valor recibido en el parametro nombre
        self.nombre = nombre
        # Se crea el atributo edad dentro del objeto
        # Se almacena el valor recibido en el parametro edad
        self.edad = edad
# Se crea un objeto llamado persona1 utilizando la clase Persona
# Se envian dos daos al constructor
# nombre y edad
persona1 = Persona("Alessita", 16)
persona2 = Persona("Mateo", 17)
# Se imprime el valor almacenado en el atributo nombre
print(Fore.LIGHTRED_EX, "❤️‍🔥" , persona1.nombre)
print(Fore.LIGHTRED_EX, "👆🏻" , persona2.nombre)


