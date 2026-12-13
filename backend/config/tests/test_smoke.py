"""Smoke tests: the project is configured correctly and can reach PostgreSQL."""

import pytest
from django.apps import apps
from django.conf import settings
from django.db import connection
from django.urls import reverse


def test_database_engine_is_postgresql():
    """The project must use PostgreSQL, never SQLite."""
    assert settings.DATABASES["default"]["ENGINE"] == "django.db.backends.postgresql"


@pytest.mark.django_db
def test_database_connection_works():
    """Django can open a real connection and run a query."""
    with connection.cursor() as cursor:
        cursor.execute("SELECT 1")
        assert cursor.fetchone() == (1,)
    assert connection.vendor == "postgresql"


def test_timezone_settings_use_utc():
    """Datetimes are stored timezone-aware, in UTC."""
    assert settings.USE_TZ is True
    assert settings.TIME_ZONE == "UTC"


def test_rest_framework_is_secure_by_default():
    """Every endpoint requires a valid JWT unless it explicitly opts out."""
    drf = settings.REST_FRAMEWORK
    assert list(drf["DEFAULT_AUTHENTICATION_CLASSES"]) == [
        "rest_framework_simplejwt.authentication.JWTAuthentication"
    ]
    assert list(drf["DEFAULT_PERMISSION_CLASSES"]) == ["rest_framework.permissions.IsAuthenticated"]


def test_django_admin_is_served_under_django_admin_prefix():
    """The Django admin must not clash with the React /admin page."""
    assert reverse("admin:index") == "/django-admin/"


@pytest.mark.parametrize("label", ["accounts", "events", "bookings"])
def test_project_apps_are_installed(label):
    """The three project apps are registered with Django."""
    assert apps.get_app_config(label).name == f"apps.{label}"
