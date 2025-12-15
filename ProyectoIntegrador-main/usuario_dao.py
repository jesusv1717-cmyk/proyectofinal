import hashlib # Librería para encriptar (la licuadora)
from dao import ConexionBD # Importamos al "conserje" que hicimos antes

class UsuarioDAO:
    def __init__(self):
        self.conexion = ConexionBD() # Preparamos la conexión

    # --- FUNCIÓN 1: ENCRIPTAR ---
    def encriptar_pass(self, contrasena):
        # 1. .encode(): Convierte el texto normal a bytes (la licuadora solo acepta bytes)
        # 2. sha256(): Es el algoritmo de la licuadora (el modelo de seguridad)
        # 3. .hexdigest(): Convierte el resultado en un texto hexadecimal legible
        return hashlib.sha256(contrasena.encode()).hexdigest()

    # --- FUNCIÓN 2: REGISTRAR ---
    def registrar_usuario(self, nombre, email, contrasena, rol):
        conn = self.conexion.conectar()
        if conn:
            try:
                cursor = conn.cursor() # El cursor es el "trabajador" que ejecuta las órdenes SQL
                
                # Encriptamos la clave antes de guardarla
                pass_segura = self.encriptar_pass(contrasena)
                
                # Query parametrizada (los ? son espacios seguros para evitar hackeos)
                sql = "INSERT INTO Usuarios (nombre, email, contrasena, rol) VALUES (?, ?, ?, ?)"
                
                # Ejecutamos la orden con los datos reales
                cursor.execute(sql, (nombre, email, pass_segura, rol))
                
                conn.commit() # ¡IMPORTANTE! El commit es el botón de "Guardar cambios". Sin esto, no se guarda nada.
                print("Usuario registrado con éxito.")
                return True
            except Exception as e:
                print(f"Error al registrar: {e}")
                return False
            finally:
                self.conexion.cerrar() # Cerramos la puerta al salir

    # --- FUNCIÓN 3: LOGIN ---
    def iniciar_sesion(self, email, contrasena):
        conn = self.conexion.conectar()
        if conn:
            try:
                cursor = conn.cursor()
                
                # Volvemos a encriptar la contraseña que ingresó el usuario para compararla
                pass_segura = self.encriptar_pass(contrasena)
                
                sql = "SELECT id, nombre, rol FROM Usuarios WHERE email = ? AND contrasena = ?"
                
                # Buscamos si existe alguien con ese email Y esa contraseña encriptada
                cursor.execute(sql, (email, pass_segura))
                
                # .fetchone() trae el primer resultado que encuentre. Si no encuentra nada, devuelve None.
                usuario = cursor.fetchone() 
                
                if usuario:
                    # Devolvemos los datos del usuario para usarlos en el menú
                    return {"id": usuario[0], "nombre": usuario[1], "rol": usuario[2]}
                else:
                    return None
            except Exception as e:
                print(f"Error en login: {e}")
                return None
            finally:
                self.conexion.cerrar()