"""
Production settings — extends base settings.py with production-specific overrides.
Used by PythonAnywhere (deploy.sh) and any production environment.
"""

from .settings import *  # noqa: F401, F403

DEBUG = False

# In production, set ALLOWED_HOSTS via environment variable
# e.g. ALLOWED_HOSTS=yourdomain.pythonanywhere.com,*.railway.app
