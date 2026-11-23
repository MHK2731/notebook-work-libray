from django.shortcuts import render


CLASS_HOME_TEMPLATES = {
    "9th": "nwl1/9th/9thHome.html",
    "10th": "nwl1/10th/10thHome.html",
    "11th": "nwl1/11th/11th Home.html",
    "12th": "nwl1/12th/12th Home.html",
}


def index(request):
    return render(request, "nwl1/index.html")


def class_home(request, level):
    return render(request, CLASS_HOME_TEMPLATES[level])
