"""Root URL configuration. API routes are added in later phases."""

from django.contrib import admin
from django.urls import path

urlpatterns = [
    # Served under /django-admin/ so it cannot be confused with the
    # React single-page app's own /admin route.
    path("django-admin/", admin.site.urls),
]
