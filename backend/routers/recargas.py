from fastapi import APIRouter
from db import get_connection
from models import RecargaRequest

router = APIRouter(prefix="/recargas", tags=["Recargas"])

@router.post("/agregar")
def agregar_saldo(data: RecargaRequest):
    db = get_connection()
    cursor = db.cursor()

    cursor.execute("""
        UPDATE cuentas 
        SET saldo = saldo + %s
        WHERE id_usuario = %s
    """, (data.monto, data.id_usuario))

    cursor.execute("""
        INSERT INTO recargas (id_usuario, monto, fecha)
        VALUES (%s, %s, NOW())
    """, (data.id_usuario, data.monto))

    db.commit()
    cursor.close()
    db.close()

    return {"status": "ok"}
