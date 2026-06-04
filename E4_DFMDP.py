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
numero = int(input("Introduce un numero en la lista: "))
while numero>=0:
      lista.append(numero)
      numero = int(input("Introduce un numero a la lista: "))

for numero in lista:
      print(numero," ",end=" ")