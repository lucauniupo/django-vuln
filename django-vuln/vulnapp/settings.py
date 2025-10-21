import os

SECRET_KEY = "SuperSecureSecretKey!!"
DEBUG = True
ALLOWED_HOSTS = ["*"]
INSTALLED_APPS = ["vulnapp"]
ROOT_URLCONF = "vulnapp.urls"
MIDDLEWARE = []

DATABASES = {
  "default": {
    "ENGINE": "django.db.backends.postgresql",
    "NAME": os.getenv("DB_NAME","appdb"),
    "USER": os.getenv("DB_USER","app"),
    "PASSWORD": os.getenv("DB_PASSWORD","app"),
    "HOST": os.getenv("DB_HOST","db"),
    "PORT": "5432",
  }
}
