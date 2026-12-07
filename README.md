# Tugas Minggu 12 - PostgreSQL + SQLAlchemy + Alembic + FastAPI

**Nama:** Samuel Purba  
**NIM:** 124140185  
**Kelas:** RA  

## Repository
https://github.com/S4MPU2/Tugas-PAW-12-Samuel-Purba

## Struktur
- `query.sql` — Bagian 1: SQL query (CREATE DB, INSERT, JOIN, GROUP BY/HAVING)
- `app/database.py` — SQLAlchemy engine + get_db() session
- `app/models.py` — Matkul model (id, kode, nama, sks)
- `app/main.py` — FastAPI GET/POST /matkul dari PostgreSQL
- `coba.py` — Cetak matkul SKS 3 urut nama
- `alembic.ini` + `alembic/` — Konfigurasi dan migrasi Alembic
- `.env.example` — Template variabel lingkungan (jangan commit .env asli)

## Cara Jalankan
1. Buat basis data PostgreSQL: `krs_124140185`
2. Jalankan `schema.sql` dan `seed.sql` dari starter P12
3. Salin `.env.example` → `.env`, isi `DATABASE_URL`
4. `pip install -r requirements.txt`
5. `alembic upgrade head`
6. `fastapi dev app/main.py`
