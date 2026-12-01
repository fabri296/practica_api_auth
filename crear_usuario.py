import getpass

from dotenv import load_dotenv
from werkzeug.security import generate_password_hash

load_dotenv()

import db

username = input("Username: ").strip()
rol = input("Rol (admin/editor): ").strip()
password = getpass.getpass("Contraseña: ")

if not username or not password:
    raise SystemExit("Username y contraseña son obligatorios")
if rol not in ("admin", "editor"):
    raise SystemExit("Rol no válido")
if db.obtener_usuario(username):
    raise SystemExit("Ese usuario ya existe")

db.crear_usuario(username, generate_password_hash(password), rol)
print(f"Usuario '{username}' creado con rol '{rol}'")