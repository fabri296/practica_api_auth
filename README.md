- Apellidos: Espejo Carrillo 
- Nombres: Daner Fabricio
- Paralelo: B
- CI: 13675539
- Fecha: 01/12/2026

# Práctica 3: Autenticación y autorización con JWT en Flask

API REST de estudiantes con login JWT y permisos por rol.

## Pasos de ejecución

1. Instalar MySQL y crear la base importando el archivo `academico1.sql`
   (DBeaver: clic derecho sobre la conexión > Tools > Execute script).
2. Crear el entorno virtual: `py -m venv venv`
3. Activarlo: `venv\Scripts\Activate.ps1`
4. Instalar dependencias: `pip install -r requirements.txt`
5. Crear el archivo `.env` con estas variables:
   DB_HOST, DB_USER, DB_PASSWORD, DB_NAME y JWT_SECRET
6. Ejecutar: `py app.py` (queda en http://127.0.0.1:5000)

## Usuarios de prueba

| username | contraseña | rol    |
|----------|------------|--------|
| admin1   | Fabri      | admin  |
| editor1  | Daner      | editor |

## Permisos

| Quién     | Qué puede hacer            |
|-----------|----------------------------|
| Sin token | GET                        |
| editor    | GET, POST, PUT             |
| admin     | GET, POST, PUT y DELETE    |