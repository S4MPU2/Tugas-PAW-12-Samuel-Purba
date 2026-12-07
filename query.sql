-- ============================================
-- TUGAS MINGGU 12 - BAGIAN 1: Basis Data & PostgreSQL
-- NIM: 124140185 (Samuel Purba, Kelas RA)
-- ============================================

-- 1. Buat basis data krs_NIM (jalankan secara terpisah di psql/pgAdmin)
-- createdb krs_124140185
-- atau: CREATE DATABASE krs_124140185;

-- Jalankan schema.sql dan seed.sql terlebih dahulu:
-- psql -d krs_124140185 -f schema.sql
-- psql -d krs_124140185 -f seed.sql

-- 2. Tambahkan diri ke tabel mahasiswa, lalu ambil 3 mata kuliah lewat INSERT ke krs
INSERT INTO mahasiswa (nim, nama) VALUES ('124140185', 'Samuel Purba');

-- Samuel Purba sebagai mahasiswa ke-4 (id=4), ambil 3 matkul semester 3:
INSERT INTO krs (mahasiswa_id, matkul_id, semester) VALUES
  (4, 1, 3),  -- Pengembangan Aplikasi Web (3 SKS)
  (4, 2, 3),  -- Pengembangan Aplikasi Mobile (3 SKS)
  (4, 5, 3);  -- Kerja Praktik (2 SKS)

-- 3. Query KRS lengkap semester 3 dengan JOIN tiga tabel
SELECT
  m.nama AS mahasiswa,
  mk.kode,
  mk.nama AS mata_kuliah,
  mk.sks,
  k.semester
FROM krs k
JOIN mahasiswa m ON k.mahasiswa_id = m.id
JOIN matkul mk ON k.matkul_id = mk.id
WHERE k.semester = 3
ORDER BY m.nama, mk.kode;

-- 4. Query total SKS per mahasiswa yang di atas 6, dengan GROUP BY dan HAVING
SELECT
  m.nama,
  SUM(mk.sks) AS total_sks
FROM krs k
JOIN mahasiswa m ON k.mahasiswa_id = m.id
JOIN matkul mk ON k.matkul_id = mk.id
WHERE k.semester = 3
GROUP BY m.id, m.nama
HAVING SUM(mk.sks) > 6
ORDER BY total_sks DESC;
