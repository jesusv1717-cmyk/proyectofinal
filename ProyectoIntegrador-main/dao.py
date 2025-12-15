import pyodbc

class ConexionBD:
    def __init__(self):
        # Configuración basada en tu imagen
        self.server = 'JESUS\SQLEXPRESS'   # <--- Tu servidor exacto
        self.database = 'proyectointegrador' 
        
        # Al usar Windows Authentication, no necesitamos user/pass aquí
        self.username = ''
        self.password = ''
        
        # Driver estándar. Si falla, intenta cambiar 17 por 18, 13 o 'SQL Server'
        self.driver = '{ODBC Driver 17 for SQL Server}'
        self.conn = None

    def conectar(self):
        """Intenta abrir la conexión y la devuelve"""
        try:
            # Usamos Trusted_Connection=yes para que entre con tu usuario de Windows
            connection_string = (
                f'DRIVER={self.driver};'
                f'SERVER={self.server};'
                f'DATABASE={self.database};'
                f'Trusted_Connection=yes;'
            )
            
            self.conn = pyodbc.connect(connection_string)
            return self.conn
            
        except Exception as e:
            print(f"ERROR DE CONEXIÓN: {e}")
            print("Consejo: Verifica que tengas instalado el 'ODBC Driver 17 for SQL Server'.")
            return None

    def cerrar(self):
        """Cierra la conexión si está abierta"""
        if self.conn:
            self.conn.close()