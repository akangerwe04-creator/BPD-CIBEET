#!/bin/bash
# ── Script deploy untuk PythonAnywhere ────────────────────────────────────────
# Jalankan dari direktori bpd_cibeet di PythonAnywhere Bash console:
#   bash deploy.sh

set -e  # Hentikan jika ada error

echo "=== Deploy E-Rekap BPD Cibeet ke PythonAnywhere ==="

# 1. Install dependencies
echo "[1/5] Install dependencies..."
pip install -r requirements.txt

# 2. Buat folder logs jika belum ada
echo "[2/5] Membuat folder logs..."
mkdir -p logs
touch logs/django_error.log

# 3. Collect static files
echo "[3/5] Collect static files..."
DJANGO_SETTINGS_MODULE=config.settings_production python manage.py collectstatic --noinput

# 4. Jalankan migrasi database
echo "[4/5] Migrasi database..."
DJANGO_SETTINGS_MODULE=config.settings_production python manage.py migrate

# 5. Reload web app (PythonAnywhere)
echo "[5/5] Selesai! Reload web app di dashboard PythonAnywhere."
echo ""
echo "✓ Deploy selesai!"
echo ""
echo "Langkah selanjutnya:"
echo "  - Buka dashboard PythonAnywhere"
echo "  - Klik tombol 'Reload' di tab Web"
