"""Settings for the automated test suite (same PostgreSQL engine as development)."""

from .base import *  # noqa: F403

SECRET_KEY = "test-only-secret-key-never-use-outside-the-test-suite-0123456789"
DEBUG = False
