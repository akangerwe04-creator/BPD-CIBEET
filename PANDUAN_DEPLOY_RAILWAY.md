# Panduan Deploy Gratis ke Railway

## Kenapa Railway?
- **Gratis $5 credit/bulan** — cukup untuk app desa yang tidak 24/7
- Tidak ada "sleep" seperti Render
- Deploy mudah lewat GitHub
- Tidak perlu kartu kredit untuk daftar

---

## LANGKAH 1 — Upload kode ke GitHub

### 1a. Daftar GitHub (jika belum punya)
- Buka https://github.com → Sign up → gratis

### 1b. Buat repository baru
1. Klik tombol **"+"** → **New repository**
2. Nama: `bpd-cibeet-erekap`
3. Pilih **Private** (agar data aman)
4. Klik **Create repository**

### 1c. Upload kode dari komputer

Buka **Command Prompt** atau **PowerShell** di folder `bpd_cibeet`, lalu jalankan:

```bash
git init
git add .
git commit -m "Initial commit - E-Rekap BPD Cibeet"
git branch -M main
git remote add origin https://github.com/USERNAMEGITHUB/bpd-cibeet-erekap.git
git push -u origin main
```

> Ganti `USERNAMEGITHUB` dengan username GitHub kamu

---

## LANGKAH 2 — Deploy ke Railway

### 2a. Daftar Railway
1. Buka https://railway.app
2. Klik **"Start a New Project"**
3. Login dengan akun **GitHub** (klik "Login with GitHub")
4. Izinkan Railway mengakses GitHub

### 2b. Buat project baru
1. Klik **"New Project"**
2. Pilih **"Deploy from GitHub repo"**
3. Pilih repository `bpd-cibeet-erekap`
4. Railway akan mulai build otomatis

### 2c. Set Environment Variables
1. Klik project yang baru dibuat
2. Klik tab **"Variables"**
3. Klik **"New Variable"** dan tambahkan satu per satu:

| Variable | Nilai |
|----------|-------|
| `DJANGO_ENV` | `production` |
| `SECRET_KEY` | (buat acak, lihat cara di bawah) |
| `ALLOWED_HOSTS` | `*.railway.app` |

**Cara buat SECRET_KEY:**
Buka https://djecrety.ir/ → klik Generate → copy hasilnya

### 2d. Tunggu deploy selesai
- Railway akan otomatis build dan deploy
- Lihat progress di tab **"Deployments"**
- Jika ada error, klik deployment → lihat log

---

## LANGKAH 3 — Akses aplikasi

### 3a. Dapatkan URL
1. Klik tab **"Settings"**
2. Scroll ke **"Domains"**
3. Klik **"Generate Domain"**
4. URL akan seperti: `bpd-cibeet-erekap-production.up.railway.app`

### 3b. Login pertama
- Buka URL tersebut di browser
- Login dengan: **admin / Admin@2026**
- **Segera ganti password!**

---

## LANGKAH 4 — Isi data awal (opsional)

Jika ingin mengisi data demo (dusun, TPS, kandidat, akun KPPS):

1. Di Railway → klik project → tab **"Settings"**
2. Scroll ke **"Deploy"** → klik **"Railway CLI"** atau gunakan fitur **"Run Command"**
3. Jalankan:
   ```
   python manage.py seed_data
   ```

---

## Troubleshooting

### App tidak bisa dibuka / Error 500
1. Di Railway → klik deployment terbaru
2. Lihat **Build Logs** dan **Deploy Logs**
3. Cari baris yang dimulai dengan `ERROR`

### CSS tidak muncul (tampilan rusak)
Pastikan variable `DJANGO_ENV=production` sudah diset di Variables.

### "DisallowedHost" error
Tambahkan domain Railway ke variable `ALLOWED_HOSTS`:
```
*.railway.app,namaapp.up.railway.app
```

---

## Update kode setelah perubahan

Setiap kali ada perubahan kode di komputer:
```bash
git add .
git commit -m "Update: deskripsi perubahan"
git push
```

Railway akan otomatis deploy ulang dalam ~2 menit.

---

## Informasi Akun Default

| Role | Username | Password |
|------|----------|----------|
| Admin | `admin` | `Admin@2026` |

> **Ganti password segera setelah login pertama!**
> Menu: klik nama user → Change Password

---

## URL Aplikasi

```
https://NAMA-APP.up.railway.app/accounts/login/
```
