from functools import wraps

from flask import jsonify
from flask_jwt_extended import verify_jwt_in_request, get_jwt


def rol_requerido(*roles):
    def decorador(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            verify_jwt_in_request()          # 401 si falta el token o es inválido
            if get_jwt().get("rol") not in roles:
                return jsonify({"error": "no tienes permisos"}), 403
            return fn(*args, **kwargs)
        return wrapper
    return decorador