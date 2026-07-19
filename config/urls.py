from django.contrib import admin
from django.urls import path

from core.views import health_check, home

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", home, name="home"),
    path("health/", health_check, name="health"),
]
