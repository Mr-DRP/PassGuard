from django.urls import path
from . import views

urlpatterns = [
    path("", views.generator_view, name="generator"),
    path("api/generate/", views.generate_api, name="generate_api"),
]
