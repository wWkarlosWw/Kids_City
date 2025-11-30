from fastapi import APIRouter, HTTPException
from db import get_connection
from models import RFIDScan
import math
from datetime import datetime

router = APIRouter(prefix="/turnos", tags=["Turnos"])

PRECIO_DEFECTO = 1.0
PAUSA_MINUTOS = 5


def obtener_precio():
    db = get_connection()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT precio_minuto FROM configuracion ORDER BY id DESC LIMIT 1")
    row = cursor.fetchone()
    cursor.close()
    db.close()
    return row["precio_minuto"] if row else PRECIO_DEFECTO


@router.post("/scan")
def escaneo(data: RFIDScan):
    precio = obtener_precio()
    db = get_connection()
    cursor = db.cursor(dictionary=True)

    # VALIDAR TARJETA Y PIN
    cursor.execute("""
        SELECT u.id AS id_usuario, t.id AS id_tarjeta
        FROM tarjetas t 
        JOIN usuarios u ON u.id = t.id_usuario
        WHERE t.uid_rfid = %s AND u.pin = %s AND t.estado = 'activa'
    """, (data.uid_rfid, data.pin))
    row = cursor.fetchone()

    if not row:
        return {"status": "error", "msg": "Tarjeta o PIN incorrecto"}

    id_usuario = row["id_usuario"]
    id_tarjeta = row["id_tarjeta"]

    # ¿TIENE TURNO ABIERTO?
    cursor.execute("""
        SELECT * FROM turnos 
        WHERE id_usuario=%s AND estado='abierto'
    """, (id_usuario,))
    turno = cursor.fetchone()

    # ENTRADA
    if not turno:
        cursor.execute("""
            INSERT INTO turnos 
                (id_usuario, id_tarjeta, hora_entrada, tiempo_total, tiempo_pausa, tiempo_cobrado, monto_cobrado, estado)
            VALUES (%s, %s, NOW(), 0, 0, 0, 0, 'abierto')
        """, (id_usuario, id_tarjeta))

        db.commit()
        cursor.close()
        db.close()
        return {"status": "entrada"}

    # SALIDA
    hora_entrada = turno["hora_entrada"]
    hora_salida = datetime.now()
    minutos = int((hora_salida - hora_entrada).total_seconds() / 60)

    minutos_efectivos = minutos - PAUSA_MINUTOS
    if minutos_efectivos < 1:
        minutos_efectivos = 1

    minutos_cobrados = math.ceil(minutos_efectivos)
    monto = minutos_cobrados * precio

    cursor.execute("""
        UPDATE turnos
        SET hora_salida = NOW(),
            tiempo_total = %s,
            tiempo_pausa = %s,
            tiempo_cobrado = %s,
            monto_cobrado = %s,
            estado = 'cerrado'
        WHERE id = %s
    """, (minutos, PAUSA_MINUTOS, minutos_cobrados, monto, turno["id"]))

    # Descontar saldo
    cursor.execute("""
        UPDATE cuentas 
        SET saldo = saldo - %s
        WHERE id_usuario = %s
    """, (monto, id_usuario))

    db.commit()
    cursor.close()
    db.close()

    return {
        "status": "salida",
        "minutos": minutos_cobrados,
        "monto": monto
    }
