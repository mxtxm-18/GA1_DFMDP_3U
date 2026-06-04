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

lista1 = []
lista2 = []
#Recorro la lista 1 y leo acada elemento por teclado
for indice in range (1,6):
    lista1.append(input("Dame la cadena %d: " % indice))
    #copio la lista 1 en la lista2 en orden inverso
    lista2 = lista1[::-1]

#Recorro el vector 2 para mostrar
for cadena in lista2:
    print(cadena)