from threading import Lock

from flask import Flask, jsonify, request

app = Flask(__name__)
lock = Lock()

estado = {
    "variable_compartida": 10,
    "ultimo_nodo": "ninguno"
}


@app.get("/valor")
def obtener_valor():
    with lock:
        return jsonify(estado), 200


@app.post("/valor")
def actualizar_valor():
    data = request.get_json(silent=True) or {}
    if "valor" not in data:
        return jsonify({"error": "Debes enviar la clave 'valor' en el JSON"}), 400

    origen = data.get("origen", "desconocido")
    with lock:
        estado["variable_compartida"] = data["valor"]
        estado["ultimo_nodo"] = origen
        return jsonify({"mensaje": "Valor actualizado", "estado": estado}), 200


@app.post("/incrementar")
def incrementar_valor():
    data = request.get_json(silent=True) or {}
    origen = data.get("origen", "desconocido")
    with lock:
        estado["variable_compartida"] += 1
        estado["ultimo_nodo"] = origen
        return jsonify({"mensaje": "Valor incrementado", "estado": estado}), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)