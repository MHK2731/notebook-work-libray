from django.urls import path
from . import views

app_name = "nwl1"

urlpatterns = [
    path("", views.index, name="index"),
    path("9th/", views.class_home, {"level": "9th"}, name="9thHome"),
    path("9th/", views.class_home, {"level": "9th"}, name="9th"),
    path("10th/", views.class_home, {"level": "10th"}, name="10thHome"),
    path("11th/", views.class_home, {"level": "11th"}, name="11thHome"),
    path("12th/", views.class_home, {"level": "12th"}, name="12thHome"),
    path("9th/Maths/", views.ninth_home, {"level": "9th-Maths"}, name="9th-Maths"),
    path("9th/Science/", views.ninth_home, {"level": "9th-Science"}, name="9th-Science"),
    path("9th/SST/", views.ninth_home, {"level": "9th-SST"}, name="9th-SST"),
    path("9th/English-Lit/", views.ninth_home, {"level": "9th-English lit"}, name="9th-English Lit"),
    path("9th/English-Lang/", views.ninth_home, {"level": "9th-English lang"}, name="9th-English Lang"),
    path("9th/Hindi-Lit/", views.ninth_home, {"level": "9th-Hindi lit"}, name="9th-Hindi Lit"),
    path("9th/Hindi-Lang/", views.ninth_home, {"level": "9th-Hindi lang"}, name="9th-Hindi Lang"),
    path("9th/SCQPs/", views.ninth_home, {"level": "9th-SCQPs"}, name="9th-SCQPs"),
]