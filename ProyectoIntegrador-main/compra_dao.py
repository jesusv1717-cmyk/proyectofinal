from dao import ConexionBD

class CompraDAO:
    def __init__(self):
        self.conexion = ConexionBD()

    def registrar_compra(self, id_usuario, total_clp, total_usd):
        conn = self.conexion.conectar()
        if conn:
            try:
                cursor = conn.cursor()
                # SQL para guardar la compra
                # NOTA: No enviamos la 'fecha' porque en la BD pusimos 'DEFAULT GETDATE()', 
                # así que SQL Server pone la fecha y hora automática.
                sql = "INSERT INTO Compras (id_usuario, total_clp, total_usd) VALUES (?, ?, ?)"
                
                cursor.execute(sql, (id_usuario, total_clp, total_usd))
                conn.commit() # ¡Guardar!
                
                print("¡Compra registrada exitosamente en la Base de Datos!")
                return True
            except Exception as e:
                print(f"Error al guardar la compra: {e}")
                return False
            finally:
                self.conexion.cerrar()
    
    def historial_compras(self, id_usuario):
        # Esta función es para que el usuario vea qué ha comprado antes
        conn = self.conexion.conectar()
        historial = []
        if conn:
            try:
                cursor = conn.cursor()
                sql = "SELECT id, total_clp, total_usd, fecha FROM Compras WHERE id_usuario = ?"
                cursor.execute(sql, (id_usuario,))
                
                for fila in cursor.fetchall():
                    compra = {
                        "id_compra": fila[0],
                        "total_clp": fila[1],
                        "total_usd": fila[2],
                        "fecha": fila[3]
                    }
                    historial.append(compra)
            except Exception as e:
                print(f"Error historial: {e}")
            finally:
                self.conexion.cerrar()
        return historial