import json
import urllib.request
from concurrent.futures import ThreadPoolExecutor

BASE_URL = "http://nodo1:5000"


def peticion(metodo, ruta, payload=None):
    data = None
    headers = {}
    if payload is not None:
        data = json.dumps(payload).encode("utf-8")
        headers["Content-Type"] = "application/json"

    req = urllib.request.Request(f"{BASE_URL}{ruta}", data=data, headers=headers, method=metodo)
    with urllib.request.urlopen(req, timeout=5) as resp:
        return json.loads(resp.read().decode("utf-8"))

def incrementar_uno(idx):
    return peticion("POST", "/incrementar", {"origen": f"nodo2-hilo-{idx}"})

if __name__ == "__main__":
    print("1. Reiniciando variable compartida a 0 desde nodo2:")
    ##print(peticion("POST", "/valor", {"valor": 0, "origen": "nodo2"}))

    total_hilos = 20
    print(f"\n2. Lanzando {total_hilos} incrementos concurrentes:")
    with ThreadPoolExecutor(max_workers=10) as pool:
        resultados = list(pool.map(incrementar_uno, range(total_hilos)))

    print(f"Respuestas recibidas: {len(resultados)}")
    print("Última respuesta:", resultados[-1])

    print("\n3. Estado final verificado con GET /valor:")
    estado_final = peticion("GET", "/valor")
    print(estado_final)