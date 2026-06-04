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

notas = []
for indice in range(1,6):
    while True:
        nota = int(input("Introduce la nota %d:" % indice))
        if nota>=0 and nota<=100: break
    notas.append(nota)
# Muestro resultados
print("Notas: ",end="")
for nota in notas:
    print(nota," ",end="")
print()
print("Nota media: ",sum(notas)/len(notas))
print("Nota max: ",max(notas))