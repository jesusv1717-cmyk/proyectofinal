# servicios.py
import requests

def obtener_valor_dolar():
    url = "https://mindicador.cl/api/dolar"
    try:
        # Hacemos la llamada a la web (GET)
        respuesta = requests.get(url)
        
        # Preguntamos si la llamada fue exitosa (Código 200 significa OK)
        if respuesta.status_code == 200:
            datos = respuesta.json() # Convertimos el texto JSON a un diccionario Python
            valor = datos['serie'][0]['valor'] # Buscamos el valor específico en la estructura
            return valor
        else:
            print("Error al conectar con la API.")
            return 850 # Valor por defecto si falla la API (para que no se caiga el programa)
            
    except Exception as e:
        print(f"Error de conexión: {e}")
        return 850 # Valor de respaldo