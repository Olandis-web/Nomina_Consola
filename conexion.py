import pyodbc

# Conexion a la base de datos

def conectar():
    try: 
        conn = pyodbc.connect(
            "DRIVER={ODBC Driver 17 for SQL Server};" \
            "SERVER=localhost;" \
            "DATABASE=Empresa;" \
            "Trusted_Connection=yes;"
            )
        return conn
    
    except pyodbc.Error as e:
        print("Error al conectar...", e)
        return None
