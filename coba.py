# ============================================
# TUGAS MINGGU 12 - BAGIAN 2: SQLAlchemy (coba.py)
-- NIM: 124140185 (Samuel Purba, Kelas RA)
-- ============================================

from database import SessionLocal
import models

db = SessionLocal()

# Cetak mata kuliah ber-SKS 3 urut nama
matkul_list = (
    db.query(models.Matkul)
    .filter(models.Matkul.sks == 3)
    .order_by(models.Matkul.nama)
    .all()
)

print("Mata kuliah ber-SKS 3 (urut nama):")
for m in matkul_list:
    print(f"  {m.kode} | {m.nama} | {m.sks} SKS")

db.close()
