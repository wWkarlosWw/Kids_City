from fastapi import FastAPI
from routers import usuarios, tarjetas, turnos, recargas, config

app = FastAPI(title="Parque Infantil Backend")
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(usuarios.router)
app.include_router(tarjetas.router)
app.include_router(turnos.router)
app.include_router(recargas.router)
app.include_router(config.router)
