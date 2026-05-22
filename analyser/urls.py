from django.urls import path
from . import views

urlpatterns = [
    path("checker/", views.checker_view, name="checker"),
    path("api/analyse/", views.analyse_api, name="analyse_api"),
    path("history/", views.history_view, name="history"),
]
