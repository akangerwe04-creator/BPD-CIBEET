#!/bin/bash
# Script startup untuk Railway/Render
set -e

echo "=== Starting E-Rekap BPD Cibeet ==="

# Jalankan migrasi
echo "Running migrations..."
python manage.py migrate --noinput

# Collect static files
echo "Collecting static files..."
python manage.py collectstatic --noinput

# Buat superuser jika belum ada (opsional, hapus jika tidak perlu)
echo "Checking superuser..."
python manage.py shell -c "
from apps.accounts.models import User
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@bpdcibeet.id', 'Admin@2026', role='ADMIN')
    print('Superuser admin dibuat.')
else:
    print('Superuser sudah ada.')
"

echo "=== Setup selesai, menjalankan server ==="
gunicorn config.wsgi:application --bind 0.0.0.0:$PORT --workers 2 --timeout 120
