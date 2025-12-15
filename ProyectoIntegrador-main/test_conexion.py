from dao import ConexionBD

# Instanciamos la conexión
mi_conexion = ConexionBD()
conn = mi_conexion.conectar()

if conn:
    print("CONEXIÓN EXITOSA")
    print(f"Conectado a: {mi_conexion.server}")
    
    # Probamos una consulta real
    cursor = conn.cursor()
    cursor.execute("SELECT @@VERSION")
    version = cursor.fetchone()
    print(f"Versión de SQL: {version[0][:50]}...")
    
    mi_conexion.cerrar()
else:
    print("FALLÓ LA CONEXIÓN")