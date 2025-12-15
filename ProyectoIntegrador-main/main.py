from usuario_dao import UsuarioDAO
from producto_dao import ProductoDAO
from compra_dao import CompraDAO 
from servicios import obtener_valor_dolar
import time
import re  # Libreria de correo.

def menu_principal(): 
    dao_usuario = UsuarioDAO()
    dao_producto = ProductoDAO()
    dao_compra = CompraDAO() 

    while True:
        print("\n--- SISTEMA DE COMPRAS INACAP ---")
        print("1. Registrarse")
        print("2. Iniciar Sesión")
        print("3. Salir")
        
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            print("\n--- REGISTRO ---")
            nombre = input("Nombre: ")
            
            # --- 2. VALIDACIÓN DE EMAIL ---
            while True:
                email = input("Email: ")
                # Este patrón revisa: texto + @ + texto + . + texto
                patron = r'^[\w\.-]+@[\w\.-]+\.\w+$'
                
                if re.match(patron, email):
                    break # Si coincide con el patrón, salimos del ciclo
                else:
                    print("Error: El formato debe ser ejemplo@correo.com")
            # ------------------------------

            password = input("Contraseña: ")
            rol = input("Rol (admin/cliente): ").lower()
            dao_usuario.registrar_usuario(nombre, email, password, rol)

        elif opcion == "2":
            print("\n--- LOGIN ---")
            email = input("Email: ")
            password = input("Contraseña: ")
            usuario = dao_usuario.iniciar_sesion(email, password)
            
            if usuario:
                print(f"\n ¡Bienvenido {usuario['nombre']}!")
                
                # ==================== MENÚ ADMIN ====================
                if usuario['rol'] == 'admin':
                    while True:
                        print("\n--- MENÚ ADMIN ---")
                        print("1. Agregar Producto")
                        print("2. Listar Productos")
                        print("3. Eliminar Producto")
                        print("4. Cerrar Sesión")
                        op_admin = input("Opción: ")
                        
                        if op_admin == "1":
                            nom = input("Nombre Producto: ")
                            try:
                                prec = int(input("Precio CLP: "))
                                dao_producto.agregar_producto(nom, prec)
                            except:
                                print("Error: El precio debe ser un número.")
                        elif op_admin == "2":
                            prods = dao_producto.listar_productos()
                            for p in prods:
                                print(f"ID: {p['id']} | {p['nombre']} | ${p['precio']}")
                        elif op_admin == "3":
                            id_borrar = input("ID a eliminar: ")
                            dao_producto.eliminar_producto(id_borrar)
                        elif op_admin == "4":
                            break

                # ==================== MENÚ CLIENTE ====================
                elif usuario['rol'] == 'cliente':
                    # Iniciamos variables del cliente
                    carrito = [] 
                    valor_dolar = obtener_valor_dolar()
                    print(f"Información: Dólar hoy a ${valor_dolar} CLP")
                    
                    while True:
                        print(f"\n--- MENÚ CLIENTE ({len(carrito)} productos en carrito) ---")
                        print("1. Ver Catálogo y Comprar")
                        print("2. Ver Carrito y Pagar")
                        print("3. Mis Compras Anteriores")
                        print("4. Cerrar Sesión")
                        op_cliente = input("Opción: ")
                        
                        if op_cliente == "1":
                            print("\n--- CATÁLOGO DISPONIBLE ---")
                            prods = dao_producto.listar_productos()
                            for p in prods:
                                # Cálculo visual en USD
                                usd = round(p['precio'] / valor_dolar, 2)
                                print(f"ID: {p['id']} | {p['nombre']} | CLP: ${p['precio']} (USD {usd})")
                            
                            print("\nEscribe el ID del producto para agregarlo (o '0' para volver):")
                            id_prod = input(">> ")
                            
                            # Lógica para buscar el producto seleccionado en la lista
                            producto_seleccionado = None
                            for p in prods:
                                if str(p['id']) == id_prod:
                                    producto_seleccionado = p
                                    break
                            
                            if producto_seleccionado:
                                carrito.append(producto_seleccionado)
                                print(f"{producto_seleccionado['nombre']} agregado al carrito.")
                            elif id_prod != "0":
                                print("ID no encontrado.")

                        elif op_cliente == "2":
                            if not carrito:
                                print("El carrito está vacío.")
                            else:
                                print("\n--- TU CARRITO ---")
                                total_clp = 0
                                for item in carrito:
                                    print(f"- {item['nombre']} (${item['precio']})")
                                    total_clp += item['precio']
                                
                                total_usd = round(total_clp / valor_dolar, 2)
                                
                                print("---------------------------")
                                print(f"TOTAL CLP: ${total_clp}")
                                print(f"TOTAL USD: ${total_usd}")
                                print("---------------------------")
                                
                                confirmar = input("¿Confirmar compra? (s/n): ")
                                if confirmar.lower() == 's':
                                    # GUARDAR EN BD
                                    exito = dao_compra.registrar_compra(usuario['id'], total_clp, total_usd)
                                    if exito:
                                        carrito = [] # Vaciamos el carrito
                                        print("¡Gracias por su compra!")
                        
                        elif op_cliente == "3":
                             print("\n--- MIS COMPRAS ---")
                             historial = dao_compra.historial_compras(usuario['id'])
                             for h in historial:
                                 print(f"Fecha: {h['fecha']} | CLP: ${h['total_clp']} | USD: ${h['total_usd']}")

                        elif op_cliente == "4":
                            break
            else:
                print("\nUsuario o contraseña incorrectos.")

        elif opcion == "3":
            print("¡Hasta luego!")
            break

if __name__ == "__main__":
    menu_principal()