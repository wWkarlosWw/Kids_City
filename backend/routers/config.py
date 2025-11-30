from fastapi import APIRouter
from db import get_connection
from models import ConfigPrecio

router = APIRouter(prefix="/config", tags=["Configuración"])

@router.post("/precio")
def set_precio(data: ConfigPrecio):
    db = get_connection()
    cursor = db.cursor()

    cursor.execute("""
        INSERT INTO configuracion (precio_minuto)
        VALUES (%s)
    """, (data.precio_minuto, ))

    db.commit()
    cursor.close()
    db.close()
    return {"status": "ok"}
