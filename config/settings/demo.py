import os

from django.core.management.utils import get_random_secret_key

# La copia de demostracion trabaja siempre con una SQLite propia.
os.environ["OFFLINE_MODE"] = "True"
os.environ["DATABASE_URL"] = ""
os.environ["LICENSE_REQUIRED"] = "False"
os.environ["USE_S3"] = "False"
os.environ.setdefault("SECRET_KEY", get_random_secret_key())
render_host = os.getenv("RENDER_EXTERNAL_HOSTNAME", "").strip()
os.environ["ALLOWED_HOSTS"] = ",".join(filter(None, ["localhost", "127.0.0.1", render_host]))

from .prod import *  # noqa: E402,F401,F403
from .prod import BASE_DIR, LOCAL_DATABASE  # noqa: E402

DATABASES = {"default": {**LOCAL_DATABASE, "NAME": BASE_DIR / "db.sqlite3"}}
DATABASE_ROUTERS = []
ROOT_URLCONF = "config.demo_urls"
PASSWORD_RESET_PUBLIC_ORIGIN = f"https://{render_host}" if render_host else ""
CSRF_TRUSTED_ORIGINS = [PASSWORD_RESET_PUBLIC_ORIGIN] if render_host else []
SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")
SECURE_SSL_REDIRECT = bool(render_host)
SECURE_REDIRECT_EXEMPT = [r"^demo-version/$"]
SESSION_COOKIE_SECURE = bool(render_host)
CSRF_COOKIE_SECURE = bool(render_host)
EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"
SERVIR_MEDIA_LOCAL = True
PROFILE_PHOTOS_IN_DATABASE = True
