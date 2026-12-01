import os
import mysql.connector


def get_conexion():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME"),
    )


def _consulta(sql, params=(), uno=False):
    conn = get_conexion()
    try:
        cur = conn.cursor(dictionary=True)
        cur.execute(sql, params)
        return cur.fetchone() if uno else cur.fetchall()
    finally:
        conn.close()


def _escribir(sql, params=()):
    conn = get_conexion()
    try:
        cur = conn.cursor()
        cur.execute(sql, params)
        conn.commit()
        return cur.lastrowid, cur.rowcount
    finally:
        conn.close()


# ---------- estudiantes ----------
def listar_estudiantes():
    return _consulta(
        "SELECT e.id, e.nombre, e.apellido, e.correo, e.carrera_id, "
        "c.nombre AS carrera "
        "FROM estudiantes e LEFT JOIN carreras c ON c.id = e.carrera_id"
    )


def obtener_estudiante(id):
    return _consulta("SELECT * FROM estudiantes WHERE id = %s", (id,), uno=True)


def correo_existe(correo, excluir_id=None):
    if excluir_id is None:
        fila = _consulta(
            "SELECT id FROM estudiantes WHERE correo = %s", (correo,), uno=True)
    else:
        fila = _consulta(
            "SELECT id FROM estudiantes WHERE correo = %s AND id <> %s",
            (correo, excluir_id), uno=True)
    return fila is not None


def carrera_existe(carrera_id):
    return _consulta(
        "SELECT id FROM carreras WHERE id = %s", (carrera_id,), uno=True) is not None


def crear_estudiante(nombre, apellido, correo, carrera_id):
    nuevo_id, _ = _escribir(
        "INSERT INTO estudiantes (nombre, apellido, correo, carrera_id) "
        "VALUES (%s, %s, %s, %s)",
        (nombre, apellido, correo, carrera_id))
    return nuevo_id


def editar_estudiante(id, nombre, apellido, correo, carrera_id):
    _escribir(
        "UPDATE estudiantes SET nombre=%s, apellido=%s, correo=%s, carrera_id=%s "
        "WHERE id=%s",
        (nombre, apellido, correo, carrera_id, id))


def eliminar_estudiante(id):
    _escribir("DELETE FROM estudiantes WHERE id = %s", (id,))


# ---------- usuarios ----------
def obtener_usuario(username):
    return _consulta(
        "SELECT * FROM usuarios WHERE username = %s", (username,), uno=True)


def crear_usuario(username, password_hash, rol):
    nuevo_id, _ = _escribir(
        "INSERT INTO usuarios (username, password_hash, rol) VALUES (%s, %s, %s)",
        (username, password_hash, rol))
    return nuevo_id