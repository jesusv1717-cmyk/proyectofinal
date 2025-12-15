# producto_dao.py
from dao import ConexionBD

class ProductoDAO:
    def __init__(self):
        self.conexion = ConexionBD()

    def listar_productos(self):
        conn = self.conexion.conectar()
        lista_productos = []
        if conn:
            try:
                cursor = conn.cursor()
                sql = "SELECT id, nombre, precio_clp FROM Productos"
                cursor.execute(sql)
                
                # .fetchall() trae TODAS las filas de la tabla
                for fila in cursor.fetchall():
                    # Guardamos cada producto como un diccionario
                    producto = {
                        "id": fila[0],
                        "nombre": fila[1],
                        "precio": fila[2]
                    }
                    lista_productos.append(producto)
            except Exception as e:
                print(f"Error al listar: {e}")
            finally:
                self.conexion.cerrar()
        return lista_productos

    def agregar_producto(self, nombre, precio):
        conn = self.conexion.conectar()
        if conn:
            try:
                cursor = conn.cursor()
                sql = "INSERT INTO Productos (nombre, precio_clp) VALUES (?, ?)"
                cursor.execute(sql, (nombre, precio))
                conn.commit() # ¡Guardar cambios!
                print("Producto agregado correctamente.")
            except Exception as e:
                print(f"Error al agregar: {e}")
            finally:
                self.conexion.cerrar()

    def eliminar_producto(self, id_producto):
        conn = self.conexion.conectar()
        if conn:
            try:
                cursor = conn.cursor()
                sql = "DELETE FROM Productos WHERE id = ?"
                cursor.execute(sql, (id_producto,))
                conn.commit()
                print(" Producto eliminado.")
            except Exception as e:
                print(f"Error al eliminar: {e}")
            finally:
                self.conexion.cerrar()