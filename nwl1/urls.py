from django.urls import path
from . import views

app_name = "nwl1"

urlpatterns = [
    path("", views.index, name="index"),
    path("9th/", views.class_home, {"level": "9th"}, name="9thHome"),
    path("10th/", views.class_home, {"level": "10th"}, name="10thHome"),
    path("11th/", views.class_home, {"level": "11th"}, name="11thHome"),
    path("12th/", views.class_home, {"level": "12th"}, name="12thHome"),
]