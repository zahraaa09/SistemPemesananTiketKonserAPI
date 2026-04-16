from fastapi import FastAPI
from database import engine, Base
from routers import users, concerts, tickets

app = FastAPI(title="Sistem Pemesanan Tiket Konser")

Base.metadata.create_all(bind=engine)

app.include_router(users.router)
app.include_router(concerts.router)
app.include_router(tickets.router)

@app.get("/")
def root():
    return {"message": "Sistem Pemesanan Tiket Konser siap digunakan"}