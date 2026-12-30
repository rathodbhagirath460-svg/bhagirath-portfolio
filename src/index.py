
import os
import sys
from pathlib import Path

# Add Django project root to Python import path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
os.environ.setdefault("DJANGO_ALLOW_ASYNC_UNSAFE", "1")

from django.core.wsgi import get_wsgi_application
from workers import wsgi

application = get_wsgi_application()

Default = wsgi.entrypoint(application)
