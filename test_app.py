from app import TAREAS, agregar_tarea, app


def setup_function():
    TAREAS.clear()
    TAREAS.append({"id": 1, "titulo": "Preparar entrega de GHCR", "completada": False})


def test_inicio():
    cliente = app.test_client()
    resp = cliente.get("/")
    assert resp.status_code == 200
    assert resp.get_json()["estado"] == "ok"


def test_listar_tareas():
    cliente = app.test_client()
    resp = cliente.get("/tareas")
    assert resp.status_code == 200
    assert len(resp.get_json()["tareas"]) == 1


def test_crear_tarea_y_funcion():
    tarea = agregar_tarea("Probar docker pull")
    assert tarea["id"] == 2
    assert tarea["completada"] is False

    cliente = app.test_client()
    resp = cliente.post("/tareas", json={"titulo": "Subir captura"})
    assert resp.status_code == 201
    assert resp.get_json()["titulo"] == "Subir captura"