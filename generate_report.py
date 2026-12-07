from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable

output = "NIM_TUGAS3_PEMWEB_Samuel_Purba.pdf"
doc = SimpleDocTemplate(output, pagesize=A4, rightMargin=2*cm, leftMargin=2*cm, topMargin=2*cm, bottomMargin=2*cm)
styles = getSampleStyleSheet()
title = ParagraphStyle("title", parent=styles["Title"], fontSize=17, alignment=TA_CENTER, textColor=colors.HexColor("#17365D"), spaceAfter=6)
sub = ParagraphStyle("sub", parent=styles["Normal"], fontSize=11, alignment=TA_CENTER, spaceAfter=12)
head = ParagraphStyle("head", parent=styles["Heading2"], fontSize=12, textColor=colors.HexColor("#17365D"), spaceBefore=10, spaceAfter=5)
body = ParagraphStyle("body", parent=styles["Normal"], fontSize=9.5, leading=13, spaceAfter=4)

story = [
    Paragraph("LAPORAN TUGAS MINGGU 12", title),
    Paragraph("Basis Data PostgreSQL, SQLAlchemy, Alembic, dan FastAPI", sub),
    HRFlowable(width="100%", thickness=1, color=colors.HexColor("#17365D")),
    Spacer(1, 10),
]

info = [
    ["Nama", "Samuel Purba"], ["NIM", "124140185"], ["Kelas", "RA"],
    ["Repository", "https://github.com/S4MPU2/Tugas-PAW-12-Samuel-Purba"],
    ["Tautan commit kode", "https://github.com/S4MPU2/Tugas-PAW-12-Samuel-Purba/commit/425c98c"],
]
t = Table(info, colWidths=[4.2*cm, 12*cm])
t.setStyle(TableStyle([
    ("FONTNAME", (0,0), (0,-1), "Helvetica-Bold"),
    ("FONTSIZE", (0,0), (-1,-1), 9),
    ("VALIGN", (0,0), (-1,-1), "TOP"),
    ("BOTTOMPADDING", (0,0), (-1,-1), 5),
    ("LINEBELOW", (0,0), (-1,-1), 0.3, colors.lightgrey),
]))
story += [t, Spacer(1, 8)]

sections = [
    ("Ringkasan Perubahan", "Saya membuat query SQL untuk basis data KRS, menghubungkan aplikasi dengan PostgreSQL menggunakan SQLAlchemy, menambahkan model Matkul, serta membuat endpoint GET dan POST /matkul pada FastAPI. Saya juga menyiapkan konfigurasi Alembic dan dua migrasi: pembuatan tabel matkul dan penambahan kolom deskripsi."),
    ("Bagian 1: Basis Data PostgreSQL", "Berkas query.sql berisi perintah untuk membuat basis data krs_124140185, menambahkan Samuel Purba ke tabel mahasiswa, mengambil tiga mata kuliah pada semester 3, menampilkan KRS dengan JOIN tiga tabel, serta menghitung total SKS mahasiswa menggunakan GROUP BY dan HAVING."),
    ("Bagian 2: SQLAlchemy", "File app/database.py berisi engine dan fungsi get_db() untuk membuka serta menutup session. File app/models.py mengubah tabel matkul menjadi class Matkul dengan kolom id, kode, nama, dan sks. File coba.py menampilkan mata kuliah dengan 3 SKS secara urut berdasarkan nama. Data tetap tersimpan setelah program selesai jika db.commit() dipanggil; tanpa commit, perubahan tidak disimpan secara permanen."),
    ("Bagian 3: Alembic dan FastAPI", "Konfigurasi Alembic telah dibuat beserta migrasi awal tabel matkul dan migrasi penambahan kolom deskripsi. API FastAPI menggunakan database PostgreSQL, bukan lagi list Python. Endpoint GET /matkul mengambil data dari database, sedangkan POST /matkul menambahkan data baru dan menolak kode duplikat dengan status 409."),
    ("Keamanan Konfigurasi", "Password database tidak dimasukkan ke GitHub. Repository hanya menyimpan .env.example sebagai contoh. Berkas .env asli diabaikan oleh .gitignore."),
    ("Bagian 4", "Bagian studi kasus website UTS perlu disesuaikan dengan tema dan kode website UTS mahasiswa. Pada repository ini telah disiapkan fondasi API PostgreSQL, tetapi tabel kategori/item dan integrasi website UTS belum dapat dibuat tanpa tema serta source code website UTS yang spesifik."),
    ("Cara Menjalankan", "Buat database PostgreSQL krs_124140185, jalankan schema.sql dan seed.sql, salin .env.example menjadi .env lalu isi DATABASE_URL. Setelah dependensi terpasang, jalankan alembic upgrade head dan fastapi dev app/main.py."),
]
for h, text in sections:
    story += [Paragraph(h, head), Paragraph(text, body)]

story += [Spacer(1, 8), HRFlowable(width="100%", thickness=0.5, color=colors.grey), Spacer(1, 6), Paragraph("Dokumen ini dibuat sebagai lampiran tugas Minggu 12.", body)]
doc.build(story)
print(output)
