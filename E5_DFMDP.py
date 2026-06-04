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

lista = []
for indice in range(1,11):
    lista.append(random.randint(1,10))
# Ordeno la lista
lista.sort()
#Recorro el vector ordenado 
for numero in lista:
    print(numero, " ", end = " ")