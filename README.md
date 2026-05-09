# E-Rekap & Quick Count — Pemilihan BPD Desa Cibeet

Sistem rekapitulasi digital untuk Pemilihan Anggota Badan Permusyawaratan Desa (BPD) Cibeet, Periode 2026–2034.

## Fitur Utama

- **Dashboard Quick Count** real-time untuk Admin
- **Input Suara** mobile-first untuk petugas KPPS
- **Dua Kategori Pemilihan**: Keterwakilan Wilayah & Keterwakilan Perempuan
- **Validasi DPT**: Batas suara otomatis sesuai jumlah pemilih per TPS
- **Upload Foto C1 Plano** dengan kompresi otomatis (maks. 2MB)
- **Cross-check** rekap vs foto C1 untuk Admin
- **Kunci Data** setelah submit — hanya Admin yang bisa membuka

## Teknologi

- Python 3.12 / Django 5.0.6
- Tailwind CSS (via CDN)
- SQLite (development) / PostgreSQL (production)
- Pillow untuk kompresi gambar
- openpyxl untuk import Excel

## Instalasi

```bash
# 1. Clone / masuk ke folder
cd bpd_cibeet

# 2. Buat virtual environment
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

# 3. Install dependencies
pip install -r requirements.txt

# 4. Konfigurasi environment
cp .env.example .env
# Edit .env sesuai kebutuhan

# 5. Migrasi database
python manage.py migrate

# 6. Buat superuser Admin
python manage.py createsuperuser

# 7. Jalankan server
python manage.py runserver
```

## Struktur URL

| URL | Deskripsi |
|-----|-----------|
| `/accounts/login/` | Halaman login |
| `/` | Redirect ke dashboard sesuai role |
| `/admin/` | Dashboard Admin (quick count) |
| `/kandidat/` | Manajemen kandidat |
| `/wilayah/dusun/` | Manajemen dusun |
| `/wilayah/rw/` | Manajemen RW |
| `/wilayah/tps/` | Manajemen TPS |
| `/pemilih/` | Data pemilih DPS/DPT |
| `/pemilih/import/` | Import DPS dari Excel/CSV |
| `/rekap/beranda/` | Beranda KPPS |
| `/rekap/input/wilayah/` | Input suara wilayah (KPPS) |
| `/rekap/input/perempuan/` | Input suara perempuan (KPPS) |
| `/rekap/review/` | Review & submit (KPPS) |
| `/rekap/crosscheck/` | Cross-check rekap (Admin) |
| `/accounts/akun/` | Manajemen akun |

## Format Import DPS (Excel/CSV)

| Kolom | Keterangan |
|-------|-----------|
| NIK | 16 digit NIK |
| Nama | Nama lengkap pemilih |
| Nomor TPS | Nomor TPS sesuai data sistem |
| Hak Pilih Wilayah | 1 = Ya, 0 = Tidak |
| Hak Pilih Perempuan | 1 = Ya, 0 = Tidak |

## Logika Bisnis

1. **Kandidat Wilayah** hanya muncul di TPS yang berada di dusun yang sama
2. **Kandidat Perempuan** muncul di semua TPS
3. **Validasi suara**: Total (sah + tidak sah) ≤ DPT per kategori di TPS
4. **KPPS** hanya bisa akses TPS yang ditugaskan
5. **Setelah submit**, data terkunci — hanya Admin yang bisa membuka
6. **Foto C1** dikompresi otomatis maksimal 2MB

## Roles

- **Admin**: Akses penuh CRUD semua data, dashboard, manajemen akun
- **KPPS**: Hanya bisa input suara untuk TPS yang ditugaskan

---

© 2026 Panitia Pemilihan BPD Desa Cibeet
