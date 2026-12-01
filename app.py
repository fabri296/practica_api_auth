import os
import re
from datetime import timedelta

from dotenv import load_dotenv
from flask import Flask, request, jsonify
from flask_jwt_extended import JWTManager, create_access_token
from werkzeug.security import check_password_hash

load_dotenv()

import db
from auth import rol_requerido

app = Flask(__name__)
app.config["JWT_SECRET_KEY"] = os.getenv("JWT_SECRET")
app.config["JWT_ACCESS_TOKEN_EXPIRES"] = timedelta(minutes=30)
jwt = JWTManager(app)

REGEX_CORREO = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
CAMPOS = ("nombre", "apellido", "correo", "carrera_id")


def validar_datos(data):
    if not isinstance(data, dict):
        return "se esperaba un objeto JSON"
    faltan = [c for c in CAMPOS if data.get(c) in (None, "")]
    if faltan:
        return f"campos obligatorios: {', '.join(faltan)}"
    if not REGEX_CORREO.match(str(data["correo"])):
        return "correo no válido"
    return None


@app.route("/api/login", methods=["POST"])
def login():
    data = request.get_json(silent=True)
    if not isinstance(data, dict) or not data.get("username") or not data.get("password"):
        return jsonify({"error": "username y password son obligatorios"}), 400

    usuario = db.obtener_usuario(data["username"])
    if not usuario or not check_password_hash(usuario["password_hash"], data["password"]):
        return jsonify({"error": "credenciales incorrectas"}), 401

    token = create_access_token(
        identity=usuario["username"],
        additional_claims={"rol": usuario["rol"]},
    )
    return jsonify({"access_token": token}), 200


@app.route("/api/estudiantes", methods=["GET"])
def listar_estudiantes():
    return jsonify(db.listar_estudiantes()), 200


@app.route("/api/estudiantes", methods=["POST"])
@rol_requerido("editor", "admin")
def crear_estudiante():
    data = request.get_json(silent=True)
    error = validar_datos(data)
    if error:
        return jsonify({"error": error}), 400
    if db.correo_existe(data["correo"]):
        return jsonify({"error": "el correo ya está registrado"}), 409
    if not db.carrera_existe(data["carrera_id"]):
        return jsonify({"error": "la carrera no existe"}), 400

    nuevo_id = db.crear_estudiante(
        data["nombre"], data["apellido"], data["correo"], data["carrera_id"])
    return jsonify({"mensaje": "estudiante creado", "id": nuevo_id}), 201


@app.route("/api/estudiantes/<int:id>", methods=["PUT"])
@rol_requerido("editor", "admin")
def editar_estudiante(id):
    if not db.obtener_estudiante(id):
        return jsonify({"error": "estudiante no encontrado"}), 404
    data = request.get_json(silent=True)
    error = validar_datos(data)
    if error:
        return jsonify({"error": error}), 400
    if db.correo_existe(data["correo"], excluir_id=id):
        return jsonify({"error": "el correo ya está registrado"}), 409
    if not db.carrera_existe(data["carrera_id"]):
        return jsonify({"error": "la carrera no existe"}), 400

    db.editar_estudiante(
        id, data["nombre"], data["apellido"], data["correo"], data["carrera_id"])
    return jsonify({"mensaje": "estudiante modificado", "id": id}), 200


@app.route("/api/estudiantes/<int:id>", methods=["DELETE"])
@rol_requerido("admin")
def eliminar_estudiante(id):
    if not db.obtener_estudiante(id):
        return jsonify({"error": "estudiante no encontrado"}), 404
    db.eliminar_estudiante(id)
    return jsonify({"mensaje": "estudiante eliminado", "id": id}), 200


if __name__ == "__main__":
    app.run(debug=True)