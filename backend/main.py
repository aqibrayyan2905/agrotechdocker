from fastapi import FastAPI
from sqlalchemy import create_engine, text
import os

app = FastAPI()

DATABASE_URL = os.getenv("DATABASE_URL")
engine = create_engine(DATABASE_URL)

@app.get("/")
def home():
    return {"message": "FastAPI + Cloud PostgreSQL Working!"}

@app.post("/create-farm")
def create_farm(name: str, lat: float, lon: float):
    query = text("INSERT INTO farms (name, lat, lon) VALUES (:name, :lat, :lon)")
    with engine.connect() as conn:
        conn.execute(query, {"name": name, "lat": lat, "lon": lon})
        conn.commit()
    return {"status": "Farm added"}
