from fastapi import APIRouter, HTTPException
from db import get_connection
from models import UsuarioCreate
from models import LoginUser

router = APIRouter(prefix="/usuarios", tags=["Usuarios"])

@router.post("/crear")
def crear_usuario(data: UsuarioCreate):
    db = get_connection()
    cursor = db.cursor()

    cursor.execute("""
        INSERT INTO usuarios (nombre, pin, activo, fecha_registro)
        VALUES (%s, %s, 1, NOW())
    """, (data.nombre, data.pin))
    user_id = cursor.lastrowid

    cursor.execute("""
        INSERT INTO cuentas (id_usuario, saldo, ultima_actualizacion)
        VALUES (%s, 0, NOW())
    """, (user_id,))

    db.commit()
    cursor.close()
    db.close()

    return {"status": "ok", "id_usuario": user_id}

@router.get("/listar")
def listar_usuarios():
    db = get_connection()
    cursor = db.cursor(dictionary=True)

    cursor.execute("""
        SELECT id, nombre, pin AS ci, activo, fecha_registro
        FROM usuarios
        ORDER BY id DESC
    """)
    rows = cursor.fetchall()

    cursor.close()
    db.close()

    return {"total": len(rows), "usuarios": rows}

@router.get("/buscar")
def buscar_usuario(query: str):
    db = get_connection()
    cursor = db.cursor(dictionary=True)

    like = f"%{query}%"

    cursor.execute("""
        SELECT id, nombre, pin AS ci, activo, fecha_registro
        FROM usuarios
        WHERE nombre LIKE %s OR pin LIKE %s
        ORDER BY nombre ASC
    """, (like, like))

    rows = cursor.fetchall()

    cursor.close();
    db.close();

    return {"resultados": rows}

@router.post("/login")
def login_usuario(data: LoginUser):
    db = get_connection()
    cursor = db.cursor(dictionary=True)

    cursor.execute("""
        SELECT id, nombre, pin, activo
        FROM usuarios
        WHERE pin = %s
        LIMIT 1
    """, (data.pin,))

    user = cursor.fetchone()

    cursor.close()
    db.close()

    if not user:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")

    if user["activo"] != 1:
        raise HTTPException(status_code=403, detail="Usuario desactivado")

    return {
        "status": "ok",
        "usuario": {
            "id": user["id"],
            "nombre": user["nombre"]
        }
    }
@router.get("/{id}")
def obtener_usuario(id: int):
    db = get_connection()
    cursor = db.cursor(dictionary=True)

    cursor.execute("""
        SELECT u.id, u.nombre, c.saldo
        FROM usuarios u
        LEFT JOIN cuentas c ON c.id_usuario = u.id
        WHERE u.id = %s
        LIMIT 1
    """, (id,))

    user = cursor.fetchone()

    if not user:
        raise HTTPException(status_code=404, detail="Usuario no existe")

    # Obtener último turno (para saber si está dentro y el tiempo)
    cursor.execute("""
        SELECT id, hora_entrada, hora_salida, tiempo_pausa, estado
        FROM turnos
        WHERE id_usuario = %s
        ORDER BY id DESC
        LIMIT 1
    """, (id,))
    turno = cursor.fetchone()

    cursor.close()
    db.close()

    return {
        "id": user["id"],
        "nombre": user["nombre"],
        "saldo": user["saldo"],
        "entrada_timestamp": turno["hora_entrada"] if turno and turno["estado"] == "abierto" else None,
        "pausa_fin": None  # de momento no usamos pausa aquí
    }

