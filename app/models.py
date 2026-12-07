from sqlalchemy import Column, Integer, String, CheckConstraint
from database import Base


class Matkul(Base):
    __tablename__ = "matkul"

    id = Column(Integer, primary_key=True, index=True)
    kode = Column(String(12), unique=True, nullable=False, index=True)
    nama = Column(String, nullable=False)
    sks = Column(Integer, CheckConstraint("sks BETWEEN 1 AND 6"), nullable=False)
