from pydantic import BaseModel

class LoginUser(BaseModel):
    pin: str   

class UsuarioCreate(BaseModel):
    nombre: str
    pin: str

class RecargaRequest(BaseModel):
    id_usuario: int
    monto: float

class VincularTarjeta(BaseModel):
    uid: str
    pin: str

class RFIDScan(BaseModel):
    uid_rfid: str
    pin: str

class ConfigPrecio(BaseModel):
    precio_minuto: float
