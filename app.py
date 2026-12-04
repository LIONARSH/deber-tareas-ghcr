from flask import Flask, jsonify, request

app = Flask(__name__)

TAREAS = [
    {"id": 1, "titulo": "Preparar entrega de GHCR", "completada": False}
]


def listar_tareas():
    return TAREAS


def agregar_tarea(titulo):
    nueva = {
        "id": len(TAREAS) + 1,
        "titulo": titulo,
        "completada": False
    }
    TAREAS.append(nueva)
    return nueva


@app.route("/")
def inicio():
    return jsonify({
        "servicio": "API de Tareas",
        "estado": "ok",
        "total_tareas": len(TAREAS)
    }), 200


@app.route("/tareas", methods=["GET"])
def obtener_tareas():
    return jsonify({"tareas": listar_tareas()}), 200


@app.route("/tareas", methods=["POST"])
def crear_tarea():
    datos = request.get_json(silent=True) or {}
    titulo = datos.get("titulo", "").strip()
    if not titulo:
        return jsonify({"error": "El titulo es obligatorio"}), 400
    tarea = agregar_tarea(titulo)
    return jsonify(tarea), 201


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)