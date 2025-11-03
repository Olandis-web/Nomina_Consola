import conexion
import pyodbc

# Menu general de Nomina

def menu_nomina():
    print()
    print("---Menu de Nomina---")
    print()

    print("""
    1. Crear Nomina.
    2. Agregar Empleados a Nomina.
    3. Lista de Nominas.
    4. Volver al Menu Principal""")

    print()

    opcion = int(input("Ingrese a una de las opciones: "))
    
    if opcion == 1:
        crear_nomina()
    if opcion == 2: 
        agregar_emp_nomina()
    if opcion == 3:
        consulta_nomina()
    if opcion == 4:
        print("Regresando...")
        
    # Funcion para crear una Nomina

    def crear_nomina():
        print()

    # Funcion para agregar un empleado a la Nomina

    def agregar_emp_nomina():
        print()

    # Funcion para hacer una consulta sencilla de Nominas

    def consulta_nomina():
        print()


