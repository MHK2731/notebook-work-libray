from django.urls import path
from . import views

app_name = "nwl1"

SUBJECT_ROUTES = (
    ("Maths", "Maths", "Maths"),
    ("Science", "Science", "Science"),
    ("SST", "SST", "SST"),
    ("English-Lit", "English lit", "English Lit"),
    ("English-Lang", "English lang", "English Lang"),
    ("Hindi-Lit", "Hindi lit", "Hindi Lit"),
    ("Hindi-Lang", "Hindi lang", "Hindi Lang"),
    ("SCQPs", "SCQPs", "SCQPs"),
    ("PYQs", "PYQs", "PYQs"),
)

urlpatterns = [
    path("", views.index, name="index"),
    path("9th/", views.class_home, {"level": "9th"}, name="9thHome"),
    path("9th/", views.class_home, {"level": "9th"}, name="9th"),
    path("10th/", views.class_home, {"level": "10th"}, name="10thHome"),
    path("11th/", views.class_home, {"level": "11th"}, name="11thHome"),
    path("12th/", views.class_home, {"level": "12th"}, name="12thHome"),
    path("1st/", views.class_home, {"level": "1st"}, name="1stHome"),
    path("2nd/", views.class_home, {"level": "2nd"}, name="2ndHome"),
    path("3rd/", views.class_home, {"level": "3rd"}, name="3rdHome"),
    path("4th/", views.class_home, {"level": "4th"}, name="4thHome"),
    path("5th/", views.class_home, {"level": "5th"}, name="5thHome"),
    path("6th/", views.class_home, {"level": "6th"}, name="6thHome"),
    path("7th/", views.class_home, {"level": "7th"}, name="7thHome"),
    path("8th/", views.class_home, {"level": "8th"}, name="8thHome"),
]

for grade, view, subjects in (
    ("1st", views.first_home, SUBJECT_ROUTES[:-1]),
    ("2nd", views.second_home, SUBJECT_ROUTES[:-1]),
    ("3rd", views.third_home, SUBJECT_ROUTES[:-1]),
    ("4th", views.fourth_home, SUBJECT_ROUTES[:-1]),
    ("5th", views.fifth_home, SUBJECT_ROUTES[:-1]),
    ("6th", views.sixth_home, SUBJECT_ROUTES[:-1]),
    ("7th", views.seventh_home, SUBJECT_ROUTES[:-1]),
    ("8th", views.eighth_home, SUBJECT_ROUTES[:-1]),
    ("9th", views.ninth_home, SUBJECT_ROUTES[:-1]),
    ("10th", views.tenth_home, SUBJECT_ROUTES),
    ("11th", views.eleventh_home, (SUBJECT_ROUTES[0],)),
    ("12th", views.twelth_home, (SUBJECT_ROUTES[0],)),
):
    urlpatterns.extend(
        path(
            f"{grade}/{slug}/",
            view,
            {"level": f"{grade}-{subject}"},
            name=f"{grade}-{url_name}",
        )
        for slug, subject, url_name in subjects
    )

urlpatterns.extend(
    [
        path("10th/files/pyq/<path:file_path>", views.tenth_pdf, name="10th-pdf"),
        path("10th/<path:page_path>", views.tenth_page, name="10th-page"),
        path("11th/files/pdf/<path:file_path>", views.eleventh_pdf, name="11th-pdf"),
        path("11th/<path:page_path>", views.eleventh_page, name="11th-page"),
        path("12th/files/pdf/<path:file_path>", views.class_pdf, {"grade": "12th"}, name="12th-pdf"),
        path("12th/<path:page_path>", views.class_page, {"grade": "12th"}, name="12th-page"),
        path("1st/<path:page_path>", views.class_page, {"grade": "1st"}, name="1st-page"),
        path("2nd/<path:page_path>", views.class_page, {"grade": "2nd"}, name="2nd-page"),
        path("3rd/<path:page_path>", views.class_page, {"grade": "3rd"}, name="3rd-page"),
        path("4th/<path:page_path>", views.class_page, {"grade": "4th"}, name="4th-page"),
        path("5th/<path:page_path>", views.class_page, {"grade": "5th"}, name="5th-page"),
        path("6th/<path:page_path>", views.class_page, {"grade": "6th"}, name="6th-page"),
        path("7th/<path:page_path>", views.class_page, {"grade": "7th"}, name="7th-page"),
        path("8th/<path:page_path>", views.class_page, {"grade": "8th"}, name="8th-page"),
    ]
)