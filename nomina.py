import conexion
import pyodbc

# Menu general de Nomina

def menu_nomina():
    print()
    print("---Menu de Nomina---")
    print()

    print("""
    1. Crear Nomina.
    2. Actualizar Nomina.
    3. Agregar Empleados a Nomina.
    4. Lista de Nominas.
    5. Volver al Menu Principal""")

    print()

    opcion = int(input("Ingrese a una de las opciones: "))
    
    if opcion == 1:
        crear_nomina()
    if opcion == 2:
        actualizar_nomina()
    if opcion == 3: 
        agregar_emp_nomina()
    if opcion == 4:
        consulta_nomina()
    if opcion == 5:
        print("Regresando...")
        
    # Funcion para crear una Nomina

def crear_nomina():
    conn = conexion.conectar()
    cursor = conn.cursor()

    print("---Creacion de nomina---")
    print()
        
    fechai = input("Inserte la Fecha de Inicio (YYYY-MM-DD): ")
    fechaf = input("Inserte la Fecha de Fin (YYYY-MM-DD): ")
    fechap = input("Digite la Fecha de Pago (YYYY-MM-DD): ")
    totalb = float(input("Total bruto: "))
    totald = float(input("Total Deducciones: "))
    totaln = float(input("Total Neto: "))

    sql = "INSERT INTO NOMINA (FechaInicio, FechaFin, FechaPago, TotalBruto, TotalDeducciones, TotalNeto) VALUES (?, ?, ?, ?, ?, ?)"
    values = (fechai, fechaf, fechap, totalb, totald, totaln)

    cursor.execute(sql, values)
    conn.commit()
    conn.close()
    print("Nomina creada correctamente")

    # Funcion para actualizar una nomina

def actualizar_nomina():
    print()

# Funcion para agregar un empleado a la Nomina

def agregar_emp_nomina():
    print()

# Funcion para hacer una consulta sencilla de Nominas

def consulta_nomina():
    print("---Consulta---")
    print()
    print("""
            1. Consulta General
            """)

    conn = conexion.conectar()
    cursor = conn.cursor()

    opcion = int(input("Elija una de los dos tipos de consulta: "))

    if opcion == 1:
        sql = "SELECT * FROM NOMINA"
        cursor.execute(sql)
        nomina = cursor.fetchall()

        print("---Lista de Nominas---")
        for nom in nomina:
            print(f"ID: {nom[0]} | Fecha_Inicio: {nom[1]} | Fecha_Fin: {nom[2]} | Fecha_Pago: {nom[3]} | Total_Bruto: {nom[4]} | Total_Deducciones: {nom[5]} | Total_Neto: {nom[6]}")

