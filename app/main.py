from fastapi import FastAPI, HTTPException, Depends, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

from database import engine, Base, get_db
import models

Base.metadata.create_all(bind=engine)

app = FastAPI(title="API KRS dengan PostgreSQL")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/matkul")
def list_matkul(db: Session = Depends(get_db)):
    return db.query(models.Matkul).all()


@app.post("/matkul", status_code=status.HTTP_201_CREATED)
def create_matkul(kode: str, nama: str, sks: int, db: Session = Depends(get_db)):
    existing = db.query(models.Matkul).filter(models.Matkul.kode == kode).first()
    if existing:
        raise HTTPException(status_code=409, detail=f"Matkul dengan kode {kode} sudah ada")
    matkul = models.Matkul(kode=kode, nama=nama, sks=sks)
    db.add(matkul)
    db.commit()
    db.refresh(matkul)
    return matkul
