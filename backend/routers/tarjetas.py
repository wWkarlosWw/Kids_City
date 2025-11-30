from fastapi import APIRouter, HTTPException
from db import get_connection
from models import VincularTarjeta

router = APIRouter(prefix="/tarjetas", tags=["Tarjetas"])

@router.post("/vincular")
def vincular(data: VincularTarjeta):
    db = get_connection()
    cursor = db.cursor(dictionary=True)

    cursor.execute("SELECT id FROM usuarios WHERE pin = %s", (data.pin,))
    user = cursor.fetchone()

    if not user:
        raise HTTPException(status_code=400, detail="PIN incorrecto")
    cursor.execute("""
        INSERT INTO tarjetas (id_usuario, uid_rfid, fecha_vinculo, estado)
        VALUES (%s, %s, NOW(), 'activa')
    """, (user["id"], data.uid_rfid))

    db.commit()
    cursor.close()
    db.close()

    return {"status": "ok", "msg": "Tarjeta vinculada correctamente"}

