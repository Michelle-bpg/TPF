import os
from colorama import init, Fore, Style

# Iniciamos Colorama
init(autoreset=True)

def limpiar_vista_pantalla():
    """Limpia la pantalla según el sistema operativo."""
    os.system('cls' if os.name == 'nt' else 'clear')

def imprimir_titulo(texto):
    """Imprime un título bonito en color."""
    print(f"{Fore.CYAN}{Style.BRIGHT}\n🌟=== {texto.upper()} ===🌟\n")

def imprimir_error(texto):
    """Imprime un mensaje de error con formato rojo."""
    print(f"⚠️ {Fore.RED}{Style.BRIGHT}[ERROR] {texto}{Style.RESET_ALL} ⚠️")

def imprimir_exito(texto):
    """Imprime un mensaje de éxito en verde."""
    print(f"✅ {Fore.GREEN}{Style.BRIGHT}[ÉXITO] {texto}{Style.RESET_ALL}")

def val_input_str(attr): 
    """
    Solicita un string no vacío.
    Args:
        attr (str): Nombre del atributo que se solicita.
    Return:
        str: El string ingresado por el usuario.
    """
    while True:
        dato=input(f" {attr} ").strip()
        if dato !="":
            return dato
        print(f"✖️ El {attr} no es valido, porfavor intente nuevamente.")
        
def val_input_float(attr):
    """
    Solicita al usuario un numero flotante positivo.
    Args:
        attr (str): ombre del atributo que se solicita.
    Return:
        float: El valor ingresado por el usuario.
    """
    while True:
        try:
            dato= float(input(f" {attr} "))
            if dato>0:
                return dato
            print(f"✖️ El {attr} no es valido, porfavor intente nuevamente.")
        except ValueError:
            print(f"✖️ El {attr} no es valido, porfavor intente nuevamente.")
            
def val_input_int(attr):
    """
    Solicita al usuario un número entero positivo.
    Args:
        attr (str): Nombre del atributo que se solicita.
    Return
        int: El valor ingresado por el usuario.
    """
    while True:
        try:
            dato = int(input(f"{attr} "))
            if dato > 0:
                return dato
            print(f"✖️ El {attr} no es válido, por favor intente nuevamente.")
        except ValueError:
            print(f"✖️ El {attr} no es válido, por favor intente nuevamente.")
