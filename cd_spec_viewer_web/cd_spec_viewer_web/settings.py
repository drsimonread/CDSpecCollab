"""
Django settings for cd_spec_viewer_web_site project.
There are parts of this file and the django admin
page that need to be updated when this is deployed
The parts of this file that need updating will be marked
with (UPDATE ON RELEASE)
"""
import os
from datetime import timedelta

from django.core.exceptions import ImproperlyConfigured
from dotenv import load_dotenv

# Paths used for file navigation by the program, setting the base directory
# and then the program will navigate from there automatiocally
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Secrets (keys and passwords) are never written in this file. They live in a file called
# .env beside manage.py, which git ignores; .env.example lists the names it needs, and
# docs/11-set-up-your-env-file.md shows how to fill it in.
load_dotenv(os.path.join(BASE_DIR, ".env"))


# SECURITY WARNING: keep the secret key used in production secret!
# Key used to pair with google and allows for google authentication
# Sign in with google (needs to be changed to special email when released)
# (UPDATE ON RELEASE)
SECRET_KEY = os.getenv("DJANGO_SECRET_KEY", "").strip()
if not SECRET_KEY or SECRET_KEY == "your_django_secret_key_here":
    raise ImproperlyConfigured(
        "DJANGO_SECRET_KEY is not set. Copy cd_spec_viewer_web/.env.example to cd_spec_viewer_web/.env "
        "and put a key of your own in it; docs/11-set-up-your-env-file.md shows how."
    )

# SECURITY WARNING: don't run with debug turned on in production!
# When you go to a page with an error, when enabled this displays
# the error on the page. When disabled, display a regular redirect error
# (UPDATE ON RELEASE)
DEBUG = True

# What hosts django allows to save the site, when released into production
# remove everything except 'cdspeccollab.smcm.edu' to prevent security vulnerabilities
# (UPDATE ON RELEASE)
ALLOWED_HOSTS = ['cdspeccollab.smcm.edu', 'localhost', '127.0.0.1', '*']


# Application definition, various "apps" that django uses for the website
INSTALLED_APPS = [
    'cdspec.apps.CdspecConfig',
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sites',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'django.forms',
    'axes',
    "crispy_forms",
    "crispy_bootstrap4",

    # Google Auth Apps
    'users',
    'allauth',
    'allauth.account',
    'allauth.socialaccount',
    'allauth.socialaccount.providers.google',

]

# The social accounts you can log in with (only google)
SOCIALACCOUNT_PROVIDERS = { 
    "google": {
        "SCOPE": [
            "profile",
            "email"
        ],
        "AUTH_PARAMS": {"access_type": "online"}
    }
}

# Various middlewares that django uses to make the program run properly
MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "whitenoise.middleware.WhiteNoiseMiddleware",
    "django.middleware.locale.LocaleMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "axes.middleware.AxesMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.common.BrokenLinkEmailsMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
    'allauth.account.middleware.AccountMiddleware',
]
# Tells django what dirctory contains the urls.py file, which is necessary
# for in website navigation
ROOT_URLCONF = 'cd_spec_viewer_web.urls'

# The templates django uses, and the directory they're stored at
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR + '/templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.template.context_processors.i18n",
                "django.template.context_processors.media",
                "django.template.context_processors.static",
                "django.template.context_processors.tz",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

# Python standard for website server integration
WSGI_APPLICATION = 'cd_spec_viewer_web.wsgi.application'

# Used for incrementing BIGINTS inside of databases
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# The database that django uses for the storage of all on site information
# Specified database configuration and how the website should connect to it
# SITE_MODE (in .env) chooses the database, in the same way as in Chesapeake Community Connect:
# "development" is a single file (SQLite), which needs no setting up; "production" is MariaDB,
# which "bash setup.sh --mariadb" sets up, writing the MARIADB_ lines in .env
SITE_MODE = os.getenv("SITE_MODE", "development")

if SITE_MODE == "development":
    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.sqlite3",
            "NAME": os.getenv("SITE_SQLITE_DB") or os.path.join(BASE_DIR, "db.sqlite3"),
        }
    }
elif SITE_MODE == "production":
    required_db_vars = ("MARIADB_HOST", "MARIADB_NAME", "MARIADB_USER", "MARIADB_PASSWORD")
    missing_db_vars = [name for name in required_db_vars if not os.getenv(name, "").strip()]
    if missing_db_vars:
        raise ImproperlyConfigured("Missing or empty MariaDB settings: " + ", ".join(missing_db_vars))

    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.mysql",
            "HOST": os.environ["MARIADB_HOST"],
            "PORT": int(os.getenv("MARIADB_PORT", "3306")),
            "NAME": os.environ["MARIADB_NAME"],
            "USER": os.environ["MARIADB_USER"],
            "PASSWORD": os.environ["MARIADB_PASSWORD"],  # from .env, never written here
            "OPTIONS": {
                "charset": "utf8mb4",
                "connect_timeout": 5,
                "init_command": "SET sql_mode='STRICT_TRANS_TABLES'",
            },
        }
    }
else:
    raise ImproperlyConfigured("SITE_MODE must be development or production")


# AUTHENTICATION
# ------------------------------------------------------------------------------
# https://docs.djangoproject.com/en/dev/ref/settings/#authentication-backends
# How the website does account authentication
AUTHENTICATION_BACKENDS = [
    "axes.backends.AxesStandaloneBackend",
    "django.contrib.auth.backends.ModelBackend",
    "allauth.account.auth_backends.AuthenticationBackend",
]
# https://docs.djangoproject.com/en/dev/ref/settings/#auth-user-model
# How the website authenticates users 
AUTH_USER_MODEL = "users.User"

# The site ID the site these settings apply to in the django admin
SITE_ID = 4 # (UPDATE ON RELEASE)

# PASSWORDS
# ------------------------------------------------------------------------------
# https://docs.djangoproject.com/en/dev/ref/settings/#password-hashers
# How the site stores passwords and the hashers it uses for them
PASSWORD_HASHERS = [
    'django.contrib.auth.hashers.PBKDF2PasswordHasher',
    'django.contrib.auth.hashers.PBKDF2SHA1PasswordHasher',
    'django.contrib.auth.hashers.BCryptSHA256PasswordHasher',
    'django.contrib.auth.hashers.ScryptPasswordHasher',
]
# https://docs.djangoproject.com/en/dev/ref/settings/#auth-password-validators
# How django allauth will verify passwords and accounts
AUTH_PASSWORD_VALIDATORS = [
    {
        "NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"
    },
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]

# https://docs.djangoproject.com/en/dev/ref/settings/#form-renderer
# How django renders the cripsy forms for login
FORM_RENDERER = "django.forms.renderers.TemplatesSetting"

# http://django-crispy-forms.readthedocs.io/en/latest/install.html#template-packs
# The template used for account creation and logging in
CRISPY_TEMPLATE_PACK = "bootstrap4"

# SECURITY
# ------------------------------------------------------------------------------
# https://docs.djangoproject.com/en/dev/ref/settings/#session-cookie-httponly
SESSION_COOKIE_HTTPONLY = True
# https://docs.djangoproject.com/en/dev/ref/settings/#csrf-cookie-httponly
CSRF_COOKIE_HTTPONLY = True
# https://docs.djangoproject.com/en/dev/ref/settings/#secure-browser-xss-filter
SECURE_BROWSER_XSS_FILTER = True
# https://docs.djangoproject.com/en/dev/ref/settings/#x-frame-options
X_FRAME_OPTIONS = "DENY"
# https://docs.djangoproject.com/en/dev/ref/settings/#secure-proxy-ssl-header
SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")
# https://docs.djangoproject.com/en/dev/ref/settings/#secure-ssl-redirect
SECURE_SSL_REDIRECT = False #TODO This is only required for offline.
# https://docs.djangoproject.com/en/dev/ref/settings/#session-cookie-secure
SESSION_COOKIE_SECURE = True
# https://docs.djangoproject.com/en/dev/ref/settings/#csrf-cookie-secure
CSRF_COOKIE_SECURE = True
# https://docs.djangoproject.com/en/dev/topics/security/#ssl-https
# https://docs.djangoproject.com/en/dev/ref/settings/#secure-hsts-seconds
# TODO: set this to 60 seconds first and then to 518400 once you prove the former works
SECURE_HSTS_SECONDS = 60
# https://docs.djangoproject.com/en/dev/ref/settings/#secure-hsts-include-subdomains
SECURE_HSTS_INCLUDE_SUBDOMAINS = True

# https://docs.djangoproject.com/en/dev/ref/settings/#secure-hsts-preload
SECURE_HSTS_PRELOAD = True
# https://docs.djangoproject.com/en/dev/ref/middleware/#x-content-type-options-nosniff
SECURE_CONTENT_TYPE_NOSNIFF = True

# EMAIL
# ------------------------------------------------------------------------------
# With no email settings in .env, emails are printed in the runserver terminal instead of being
# sent, so the site works on a development VM with no email account at all. The project's Google
# account is federated (it has no password), so it cannot be used with the settings below; they
# are for a mail service that takes a user name and password.
EMAIL_BACKEND = os.getenv("EMAIL_BACKEND", "django.core.mail.backends.console.EmailBackend")
EMAIL_HOST = os.getenv("EMAIL_HOST", "localhost")
EMAIL_PORT = int(os.getenv("EMAIL_PORT", "587"))
EMAIL_USE_TLS = os.getenv("EMAIL_USE_TLS", "true").lower() == "true"
EMAIL_HOST_USER = os.getenv("EMAIL_HOST_USER", "") # The user name for the mail service
EMAIL_HOST_PASSWORD = os.getenv("EMAIL_HOST_PASSWORD", "") # Its password; only ever in .env
DEFAULT_FROM_EMAIL = os.getenv("DEFAULT_FROM_EMAIL", "CD Spec Viewer Web <noreply@example.com>") # Email address the
# confirmation email appears as to the user
EMAIL_TIMEOUT = 5 # If an email takes more that 5 seconds to send to the user, show error
SERVER_EMAIL = DEFAULT_FROM_EMAIL # Email that django uses for sending issues to admins
EMAIL_SUBJECT_PREFIX = "[CD Spec Viewer Web]" # django uses this as an email header prefix


# ADMIN
# ------------------------------------------------------------------------------
# Django Admin URL.
ADMIN_URL = "cdspec_divine_administrator"

#Axes limits failed sign in attempts on admin portal 
AXES_FAILURE_LIMIT = 5
AXES_COOLOFF_TIME = timedelta(minutes=30)
AXES_ONLY_ADMIN_SITE = True
# When there is an error on the deployed site, they are sent to the below email 
ADMINS = [("""COSC420 SMCM""", "sread@smcm.edu")]
# https://docs.djangoproject.com/en/dev/ref/settings/#managers
MANAGERS = ADMINS

# LOGGING
# ------------------------------------------------------------------------------
# https://docs.djangoproject.com/en/dev/ref/settings/#logging
# See https://docs.djangoproject.com/en/dev/topics/logging for
# more details on how to customize your logging configuration.
LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "formatters": {
        "verbose": {
            "format": "%(levelname)s %(asctime)s %(module)s "
            "%(process)d %(thread)d %(message)s"
        }
    },
    "handlers": {
        "console": {
            "level": "DEBUG",
            "class": "logging.StreamHandler",
            "formatter": "verbose",
        }
    },
    "root": {"level": "INFO", "handlers": ["console"]},
}

# django-allauth / user logging in settings
# ------------------------------------------------------------------------------
ACCOUNT_ALLOW_REGISTRATION = True
# https://django-allauth.readthedocs.io/en/latest/configuration.html
# a member signs in with a username or an email address, and a password: the same in Chesapeake Community Connect
ACCOUNT_LOGIN_METHODS = {"username", "email"}
# what the sign-up form asks for; a star marks what must be given
ACCOUNT_SIGNUP_FIELDS = ["email*", "username*", "password1*", "password2*"]
# https://django-allauth.readthedocs.io/en/latest/configuration.html
ACCOUNT_EMAIL_VERIFICATION = "mandatory"
# https://django-allauth.readthedocs.io/en/latest/configuration.html
ACCOUNT_ADAPTER = "users.adapters.AccountAdapter"
# https://django-allauth.readthedocs.io/en/latest/configuration.html
SOCIALACCOUNT_ADAPTER = "users.adapters.SocialAccountAdapter"

SOCIALACCOUNT_AUTO_SIGNUP = True  # Automatically create a social account if an email matches

# https://docs.djangoproject.com/en/dev/ref/settings/#login-url
# Where when logging in the user is directed to
LOGIN_URL = "account_login"

# When the user logs out or logs in, redirect them to '/' which is the homepage
LOGIN_REDIRECT_URL = '/'
LOGOUT_REDIRECT_url = '/'

# Internationalization
# https://docs.djangoproject.com/en/1.11/topics/i18n/

LANGUAGE_CODE = 'en-us'

TIME_ZONE = "America/New_York"

USE_I18N = True

USE_L10N = True

USE_TZ = True

# https://docs.djangoproject.com/en/dev/ref/settings/#site-id

# Static files (CSS, JavaScript, Images)
# https://docs.djangoproject.com/en/1.11/howto/static-files/

STATIC_URL = "/static/"
STATICFILES_DIRS = [os.path.join(BASE_DIR, "static")]
STATIC_ROOT = os.path.join(BASE_DIR, "staticfiles")

MEDIA_URL = '/media/'
