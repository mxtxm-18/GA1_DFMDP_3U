# Ejercicios de Listas
# DFMDP
import pyfiglet
import random
from colorama import init, Fore, Back, Style
from rich.console import Console
init()
titulo = pyfiglet.figlet_format("Daniel")
print(Fore.CYAN + titulo + Style.RESET_ALL)
print(Fore.GREEN + "Texto en color green")

import random
lista_numeros = []
# Priemr recorrido para leer la lista
for indice in range(1,11):
    lista_numeros.append(random.randint(1,10))
# Segundo recorrido para mostrar el resultado
for numero in lista_numeros:
    print(numero,"2",numero**2,"2",numero**3)