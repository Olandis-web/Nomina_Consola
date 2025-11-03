import pyodbc
import conexion

# Menu general de Empleados

def menu_empleado():
    print()
    print("---Menu de Empleado---")
    print()

    print("""
    1. Insertar Empleado.
    2. Actualizar Empleado.
    3. Eliminar Empleado.
    4. Lista de Empleados.
    5. Volver al menu principal.""")

    print()

    opcion = int(input("Ingrese a una de las opciones: "))

    if opcion == 1:
        inserta_empleado()
    if opcion == 2:
        actualiza_empleado()
    if opcion == 3:
        elimina_empleado()
    if opcion == 4:
        consulta_empleado()
    if opcion == 5:
        print("Regresando...")

    

# Funcion que permite al usuario insertar un empleado a la base de datos. Tambien muestra departamentos, debido a la normalizacion de la DB

def inserta_empleado():
    print("---Digite al nuevo empleado---")
    conn = conexion.conectar()
    cursor = conn.cursor()

    cedula = input("Cedula: ")
    print()
    nombre = input("Nombre: ")
    print()
    apellido = input("Apellido: ")
    print()
    nacim = input("Fecha de Nacimiento (YYYY-MM-DD): ")
    print()
    puesto = input("Puesto: ")
    print()
    base = float(input("Salario Base: "))
    
    mostrar_departamento(cursor)
    id_dept = int(input("Ingrese el ID del Departamento: "))

    sql = "INSERT INTO EMPLEADOS (Cedula, Nombre, Apellido, FechaNacimiento, Puesto, SalarioBase, DepartamentoID) VALUES(?, ?, ?, ?, ?, ?, ?)"

    values = (cedula, nombre, apellido, nacim, puesto, base, id_dept)

    cursor.execute(sql, values)
    conn.commit()
    conn.close()
    print("Empleado insertado correctamente")

# Funcion para mostrar departamentos de empleados al insertar, actualizar o eliminar

def mostrar_departamento(cursor):
    cursor.execute("SELECT DepartamentoID, Nombre FROM Departamentos")
    print("---Departamentos---")
    for dep in cursor.fetchall():
        print(f"{dep.DepartamentoID} - {dep.Nombre}")

# Funcion para actualizar empleados

def actualiza_empleado():
    print("---Actualizar Empleado---")
    print()
    conn = conexion.conectar()
    cursor = conn.cursor()

    print()
    nombre = input("Inserte el nombre del Empleado: ")

    sql = "SELECT * FROM Empleados WHERE Nombre = ?"
    cursor.execute(sql, (nombre,))
    emp = cursor.fetchone()

    if emp:
        print(f"ID: {emp[0]} | DepartamentoID: {emp[1]} | Cedula: {emp[2]} | Nombre: {emp[3]} {emp[4]} | Fecha_Nacimiento: {emp[5]} | Fecha_Ingreso: {emp[6]} | Puesto: {emp[7]} | Salario_Base: {emp[8]}")
    else:
        print("Empleado no encontrado...")

    print("Digite la informacion nueva")
    print()
    
    Nueva_Cedula = input("Nueva_Cedula: ")
    Nuevo_Nombre = input("Nuevo Nombre: ")
    Nuevo_Apellido = input("Nuevo_Apellido: ")
    Nueva_FechaNac = input("Nueva_Fecha_Nacimiento: ")
    Nuevo_Puesto = input("Nuevo_Puesto: ")
    Nuevo_Salario = input("Nuevo_Salario: ")

    id_og = emp[0]

    mostrar_departamento(cursor)
    id_dept = int(input("Ingrese el ID del Departamento: "))

    sql = "UPDATE Empleados SET Cedula = ?, Nombre = ?, Apellido = ?, FechaNacimiento = ?, Puesto = ?, SalarioBase = ?, DepartamentoID = ? Where EmpleadoID = ?"

    values = (Nueva_Cedula, Nuevo_Nombre, Nuevo_Apellido, Nueva_FechaNac, Nuevo_Puesto, Nuevo_Salario, id_dept, id_og)
    cursor.execute(sql, values)
    conn.commit()
    conn.close()
    print("Empleado actualizado correctamente")

# Funcion que permite al usuario eliminar un empleado

def elimina_empleado():
    print("---Eliminar Empleado---")
    print()

    conn = conexion.conectar()
    cursor = conn.cursor()

    nombre = input("Inserte el nombre del Empleado a eliminar: ")
    sql = "SELECT * FROM Empleados WHERE Nombre = ?"
    cursor.execute(sql, (nombre,))
    emp = cursor.fetchone()

    if emp:
        print(f"ID: {emp[0]} | DepartamentoID: {emp[1]} | Cedula: {emp[2]} | Nombre: {emp[3]} {emp[4]} | Fecha_Nacimiento: {emp[5]} | Fecha_Ingreso: {emp[6]} | Puesto: {emp[7]} | Salario_Base: {emp[8]}")
    else:
        print("Empleado no encontrado...")

    print()
    e_id = int(input("Inserte la ID del empleado a eliminar: "))

    sql = "DELETE FROM Empleados WHERE EmpleadoID = ?"
    value =(e_id) 

    cursor.execute(sql, value)

    conn.commit()
    conn.close()
    print("Empleado eliminado correctamente")

# Funcion que sirve para hacer una consulta sencilla de empleados en la base de datos

def consulta_empleado():
    print("---Lista de Empleados---")
    print()

    print("""
    1. Toda la lista.
    2. Buscar Empleado especifico""")

    conn = conexion.conectar()
    cursor = conn.cursor()

    opcion = int(input("Seleccione una de las opciones: "))

    if opcion == 1:
        sql = "SELECT * FROM Empleados"
        cursor.execute(sql)
        empleados = cursor.fetchall()
        
        print("---Lista de Empleados---")
        for emp in empleados:
            print(f"ID: {emp[0]} | DepartamentoID: {emp[1]} | Cedula: {emp[2]} | Nombre: {emp[3]} {emp[4]} | Fecha_Nacimiento: {emp[5]} | Fecha_Ingreso: {emp[6]} | Puesto: {emp[7]} | Salario_Base: {emp[8]}")

    if opcion == 2:
        nombre = input("Inserte el nombre del Empleado: ")
        sql = "SELECT * FROM Empleados WHERE Nombre = ?"
        cursor.execute(sql, (nombre,))
        emp = cursor.fetchone()

        if emp:
            print(f"ID: {emp[0]} | DepartamentoID: {emp[1]} | Cedula: {emp[2]} | Nombre: {emp[3]} {emp[4]} | Fecha_Nacimiento: {emp[5]} | Fecha_Ingreso: {emp[6]} | Puesto: {emp[7]} | Salario_Base: {emp[8]}")
        else:
            print("Empleado no encontrado...")

        conn.close()
    