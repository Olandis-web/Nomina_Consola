import pyodbc
import conexion
import empleado
import nomina

# Menu general del programa

def menu():
    print("---Sistema de Nomina (Practica)---")
    print()

    print("---Menu Principal---")

    print("""
    1. Menu de Empleados.
    2. Menu de Nomina. 
    3. Salir del programa.""")

    print()

    opcion = int(input("Ingrese una de las opciones: "))
    if (opcion == 1):
        empleado.menu_empleado()

    elif (opcion == 2):
        nomina.menu_nomina()

    elif (opcion == 3):
        print("Saliendo del programa...")
        exit()

while True:
    menu()