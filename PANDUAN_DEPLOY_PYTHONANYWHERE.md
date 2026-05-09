# Panduan Deploy E-Rekap BPD Cibeet ke PythonAnywhere

## Persiapan

### 1. Daftar PythonAnywhere
- Buka https://www.pythonanywhere.com
- Klik **"Start running Python online in less than a minute!"**
- Pilih plan **Hacker ($5/bulan)** — plan gratis tidak mendukung akses internet dari kode
- Daftar dengan email, catat **username** kamu (contoh: `bpdcibeet`)

---

## Langkah Deploy

### 2. Upload kode ke PythonAnywhere

**Cara A — Upload ZIP (paling mudah):**
1. Di komputer lokal, zip folder `bpd_cibeet/`
2. Di dashboard PythonAnywhere → **Files** → Upload file ZIP
3. Buka **Bash console** (menu Consoles → Bash)
4. Jalankan:
   ```bash
   cd ~
   unzip bpd_cibeet.zip
   ```

**Cara B — Git (jika sudah ada di GitHub):**
```bash
cd ~
git clone https://github.com/USERNAME/REPO.git bpd_cibeet
```

---

### 3. Setup Virtual Environment

Di Bash console PythonAnywhere:
```bash
cd ~
python3.12 -m venv venv
source venv/bin/activate
cd bpd_cibeet
pip install -r requirements.txt
```

---

### 4. Buat Database MySQL

1. Dashboard PythonAnywhere → tab **Databases**
2. Klik **"Create a database"**
3. Nama database: `bpdcibeet` (akan jadi `USERNAMEKAMU$bpdcibeet`)
4. Catat **password** database

---

### 5. Buat file .env

Di Bash console:
```bash
cd ~/bpd_cibeet
cp .env.production.example .env
nano .env
```

Isi file `.env` (ganti semua nilai):
```
SECRET_KEY=buat-secret-key-acak-panjang-minimal-50-karakter
DEBUG=False
ALLOWED_HOSTS=bpdcibeet.pythonanywhere.com

DB_NAME=bpdcibeet$bpdcibeet
DB_USER=bpdcibeet
DB_PASSWORD=password-database-kamu
DB_HOST=bpdcibeet.mysql.pythonanywhere-services.com
```

> **Cara buat SECRET_KEY:**
> ```bash
> python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
> ```

Simpan dengan `Ctrl+X` → `Y` → `Enter`

---

### 6. Jalankan Deploy Script

```bash
cd ~/bpd_cibeet
source ~/venv/bin/activate
bash deploy.sh
```

Script ini akan:
- Install semua dependencies
- Collect static files
- Jalankan migrasi database

---

### 7. Buat Superuser Admin

```bash
cd ~/bpd_cibeet
source ~/venv/bin/activate
DJANGO_SETTINGS_MODULE=config.settings_production python manage.py createsuperuser
```

Atau jalankan seed data:
```bash
DJANGO_SETTINGS_MODULE=config.settings_production python manage.py seed_data
```

---

### 8. Setup Web App di PythonAnywhere

1. Dashboard → tab **Web** → **"Add a new web app"**
2. Pilih domain: `bpdcibeet.pythonanywhere.com`
3. Pilih **Manual configuration**
4. Pilih **Python 3.12**
5. Klik **Next**

**Konfigurasi di halaman Web:**

**Source code:**
```
/home/bpdcibeet/bpd_cibeet
```

**Working directory:**
```
/home/bpdcibeet/bpd_cibeet
```

**Virtualenv:**
```
/home/bpdcibeet/venv
```

**WSGI configuration file:**
- Klik link file WSGI yang ada
- Hapus semua isi
- Copy-paste isi file `pythonanywhere_wsgi.py`
- Ganti `USERNAMEKAMU` dengan username kamu
- Klik **Save**

---

### 9. Setup Static Files

Di halaman Web, scroll ke **Static files**:

| URL | Directory |
|-----|-----------|
| `/static/` | `/home/bpdcibeet/bpd_cibeet/staticfiles` |
| `/media/` | `/home/bpdcibeet/bpd_cibeet/media` |

---

### 10. Reload & Test

1. Klik tombol **Reload** (hijau besar) di halaman Web
2. Buka browser: `https://bpdcibeet.pythonanywhere.com`
3. Login dengan akun yang sudah dibuat

---

## Troubleshooting

### Error 500 / Internal Server Error
Cek error log di: Dashboard → Web → **Error log**

### Static files tidak muncul (CSS hilang)
```bash
cd ~/bpd_cibeet
source ~/venv/bin/activate
DJANGO_SETTINGS_MODULE=config.settings_production python manage.py collectstatic --noinput
```
Lalu reload web app.

### Database connection error
- Pastikan `DB_HOST` di `.env` sudah benar
- Format: `USERNAMEKAMU.mysql.pythonanywhere-services.com`
- Pastikan database sudah dibuat di tab Databases

### ModuleNotFoundError
```bash
source ~/venv/bin/activate
pip install -r ~/bpd_cibeet/requirements.txt
```

---

## Update Kode (setelah perubahan)

```bash
cd ~/bpd_cibeet
source ~/venv/bin/activate

# Jika pakai Git:
git pull

# Jika upload manual, upload ulang file yang berubah

# Jalankan migrasi jika ada perubahan model
DJANGO_SETTINGS_MODULE=config.settings_production python manage.py migrate

# Collect static jika ada perubahan CSS/JS
DJANGO_SETTINGS_MODULE=config.settings_production python manage.py collectstatic --noinput
```

Lalu **Reload** web app di dashboard.

---

## Informasi Akun Default (setelah seed_data)

| Role | Username | Password |
|------|----------|----------|
| Admin | `admin` | `admin123` |
| KPPS 1 | `kpps001` | `kpps123` |

> **Segera ganti password setelah login pertama!**

---

## URL Aplikasi

```
https://USERNAMEKAMU.pythonanywhere.com/accounts/login/
```
