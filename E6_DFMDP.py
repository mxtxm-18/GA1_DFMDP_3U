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

dias = [31,28,31,30,31,30,31,31,30,31,31,31]
nombre_mes = ["Enero", "Febrero", "Marzo", " Abril", "Mayo", "Jumio",
              "Julio", "Agosto", "Semptiembre", "Octubre", "Nomviembre", "Diciembre"]

while True: 
    mes = int(input("Introduce un me(1-12): "))
    if mes < 1 or mes > 10:
        print("Error:  Mes incorrecto")
    if mes >= 1 and mes <= 12: break
print("El mes de ", nombre_mes[mes-1], " tiene", dias[mes-1], " dias")