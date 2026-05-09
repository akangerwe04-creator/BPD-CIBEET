"""
File WSGI untuk PythonAnywhere.

CARA PENGGUNAAN:
1. Di dashboard PythonAnywhere → tab Web → klik nama web app
2. Scroll ke bagian "Code"
3. Di field "WSGI configuration file", klik link file yang ada
4. Hapus semua isinya, ganti dengan isi file ini
5. Sesuaikan path sesuai username PythonAnywhere kamu

GANTI: /home/USERNAMEKAMU/ → path folder kamu yang sebenarnya
"""
import sys
import os

# ── Path ke folder project ────────────────────────────────────────────────────
# Ganti USERNAMEKAMU dengan username PythonAnywhere kamu
path = '/home/USERNAMEKAMU/bpd_cibeet'
if path not in sys.path:
    sys.path.insert(0, path)

# ── Settings module ───────────────────────────────────────────────────────────
os.environ['DJANGO_SETTINGS_MODULE'] = 'config.settings_production'

# ── Load .env ─────────────────────────────────────────────────────────────────
# Pastikan file .env ada di folder bpd_cibeet
from decouple import AutoConfig
config = AutoConfig(search_path=path)

# ── WSGI application ──────────────────────────────────────────────────────────
from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
