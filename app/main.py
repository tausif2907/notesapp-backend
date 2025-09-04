from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from sqlalchemy import text
import os

from . import models
from .database import engine, get_db
from . import note as note_routes

# Create tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Notes API", version="1.0.0")

# CORS
CORS_ORIGINS = os.getenv("CORS_ORIGINS", "*")
origins = [o.strip() for o in CORS_ORIGINS.split(",") if o.strip()]
if not origins:
    origins = ["*"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount routers
app.include_router(note_routes.router, prefix="/api/notes", tags=["Notes"])

@app.get("/healthz")
def healthz(db: Session = Depends(get_db)):
    try:
        # simple round-trip to DB
        db.execute(text("SELECT 1"))
        return {"status": "ok"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/")
def root():
    return {"status": "ok", "message": "Notes API running"}
