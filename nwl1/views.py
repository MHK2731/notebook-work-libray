from django.shortcuts import render


CLASS_HOME_TEMPLATES = {
    "9th": "nwl1/9th/9thHome.html",
    "10th": "nwl1/10th/10thHome.html",
    "11th": "nwl1/11th/11th Home.html",
    "12th": "nwl1/12th/12th Home.html",

}
NINTH_HOME_TEMPLATES = {
    "9th-Hindi lang": "nwl1/9th/Hindi Lang.html",
    "9th-Hindi lit": "nwl1/9th/Hindi Lit.html",
    "9th-English lang": "nwl1/9th/English Lang.html",
    "9th-English lit": "nwl1/9th/English Lit.html",
    "9th-Maths": "nwl1/9th/Maths.html",
    "9th-Science": "nwl1/9th/Science.html",
    "9th-SST": "nwl1/9th/SST.html",
    "9th-SCQPs": "nwl1/9th/SCQPs.html",
    "9th-PYQs": "nwl1/9th/PYQs.html",
}

def index(request):
    return render(request, "nwl1/index.html")


def class_home(request, level):
    return render(request, CLASS_HOME_TEMPLATES[level])


def ninth_home(request, level):
    return render(request, NINTH_HOME_TEMPLATES[level])

def tenth_home(request, level):
    return render(request, TENTH_HOME_TEMPLATES[level])

def eleventh_home(request, level):
    return render(request, ELEVENTH_HOME_TEMPLATES[level])

def twelth_home(request, level):
    return render(request, TWELTH_HOME_TEMPLATES[level])

def first_home(request, level):
    return render(request, FIRST_HOME_TEMPLATES[level])

def second_home(request, level):
    return render(request, SECOND_HOME_TEMPLATES[level])

def third_home(request, level):
    return render(request, THIRD_HOME_TEMPLATES[level])

def fourth_home(request, level):
    return render(request, FOURTH_HOME_TEMPLATES[level])

def fifth_home(request, level):
    return render(request, FIFTH_HOME_TEMPLATES[level])

def sixth_home(request, level):
    return render(request, SIXTH_HOME_TEMPLATES[level])

def seventh_home(request, level):
    return render(request, SEVENTH_HOME_TEMPLATES[level])

def eighth_home(request, level):
    return render(request, EIGHTH_HOME_TEMPLATES[level])
