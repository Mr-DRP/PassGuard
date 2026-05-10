from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect

urlpatterns = [
    path("admin/", admin.site.urls),
    path("accounts/", include("accounts.urls")),
    path("analyser/", include("analyser.urls")),
    path("generator/", include("generator.urls")),
    path("", lambda request: redirect("login")),
]
