from pathlib import Path, PurePosixPath

from django.http import FileResponse, Http404
from django.shortcuts import render


CLASS_HOME_TEMPLATES = {
    "9th": "nwl1/9th/9thHome.html",
    "10th": "nwl1/10th/10thHome.html",
    "11th": "nwl1/11th/11th Home.html",
    "12th": "nwl1/12th/12th Home.html",
    "1st": "nwl1/1st/1stHome.html",
    "2nd": "nwl1/2nd/2ndHome.html",
    "3rd": "nwl1/3rd/3rdHome.html",
    "4th": "nwl1/4th/4thHome.html",
    "5th": "nwl1/5th/5thHome.html",
    "6th": "nwl1/6th/6thHome.html",
    "7th": "nwl1/7th/7thHome.html",
    "8th": "nwl1/8th/8thHome.html",
}

TWELTH_HOME_TEMPLATES = {
    "12th-Hindi lang": "nwl1/12th/Hindi Lang.html",
    "12th-Hindi lit": "nwl1/12th/Hindi Lit.html",
    "12th-English lang": "nwl1/12th/English Lang.html",
    "12th-English lit": "nwl1/12th/English Lit.html",
    "12th-Maths": "nwl1/12th/Maths.html",
    "12th-Science": "nwl1/12th/Science.html",
    "12th-SST": "nwl1/12th/SST.html",
    "12th-SCQPs": "nwl1/12th/SCQPs.html",
    "12th-PYQs": "nwl1/12th/PYQs.html",
}
ELEVENTH_HOME_TEMPLATES = {
    "11th-Hindi lang": "nwl1/11th/Hindi Lang.html",
    "11th-Hindi lit": "nwl1/11th/Hindi Lit.html",
    "11th-English lang": "nwl1/11th/English Lang.html",
    "11th-English lit": "nwl1/11th/English Lit.html",
    "11th-Maths": "nwl1/11th/Maths.html",
    "11th-Science": "nwl1/11th/Science.html",
    "11th-SST": "nwl1/11th/SST.html",
    "11th-SCQPs": "nwl1/11th/SCQPs.html",
    "11th-PYQs": "nwl1/11th/PYQs.html",
}
TENTH_HOME_TEMPLATES = {
    "10th-Hindi lang": "nwl1/10th/Hindi Lang.html",
    "10th-Hindi lit": "nwl1/10th/Hindi Lit.html",
    "10th-English lang": "nwl1/10th/English Lang.html",
    "10th-English lit": "nwl1/10th/English Lit.html",
    "10th-Maths": "nwl1/10th/Maths.html",
    "10th-Science": "nwl1/10th/Science.html",
    "10th-SST": "nwl1/10th/SST.html",
    "10th-SCQPs": "nwl1/10th/SCQPs.html",
    "10th-PYQs": "nwl1/10th/PYQs.html",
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
EIGHTH_HOME_TEMPLATES = {
    "8th-Hindi lang": "nwl1/8th/Hindi Lang.html",
    "8th-Hindi lit": "nwl1/8th/Hindi Lit.html",
    "8th-English lang": "nwl1/8th/English Lang.html",
    "8th-English lit": "nwl1/8th/English Lit.html",
    "8th-Maths": "nwl1/8th/Maths.html",
    "8th-Science": "nwl1/8th/Science.html",
    "8th-SST": "nwl1/8th/SST.html",
    "8th-SCQPs": "nwl1/8th/SCQPs.html",
    "8th-PYQs": "nwl1/8th/PYQs.html",
}
SEVENTH_HOME_TEMPLATES = {
    "7th-Hindi lang": "nwl1/7th/Hindi Lang.html",
    "7th-Hindi lit": "nwl1/7th/Hindi Lit.html",
    "7th-English lang": "nwl1/7th/English Lang.html",
    "7th-English lit": "nwl1/7th/English Lit.html",
    "7th-Maths": "nwl1/7th/Maths.html",
    "7th-Science": "nwl1/7th/Science.html",
    "7th-SST": "nwl1/7th/SST.html",
    "7th-SCQPs": "nwl1/7th/SCQPs.html",
    "7th-PYQs": "nwl1/7th/PYQs.html",
}
SIXTH_HOME_TEMPLATES = {
    "6th-Hindi lang": "nwl1/6th/Hindi Lang.html",
    "6th-Hindi lit": "nwl1/6th/Hindi Lit.html",
    "6th-English lang": "nwl1/6th/English Lang.html",
    "6th-English lit": "nwl1/6th/English Lit.html",
    "6th-Maths": "nwl1/6th/Maths.html",
    "6th-Science": "nwl1/6th/Science.html",
    "6th-SST": "nwl1/6th/SST.html",
    "6th-SCQPs": "nwl1/6th/SCQPs.html",
    "6th-PYQs": "nwl1/6th/PYQs.html",
}
FIFTH_HOME_TEMPLATES = {
    "5th-Hindi lang": "nwl1/5th/Hindi Lang.html",
    "5th-Hindi lit": "nwl1/5th/Hindi Lit.html",
    "5th-English lang": "nwl1/5th/English Lang.html",
    "5th-English lit": "nwl1/5th/English Lit.html",
    "5th-Maths": "nwl1/5th/Maths.html",
    "5th-Science": "nwl1/5th/Science.html",
    "5th-SST": "nwl1/5th/SST.html",
    "5th-SCQPs": "nwl1/5th/SCQPs.html",
    "5th-PYQs": "nwl1/5th/PYQs.html",
}
FOURTH_HOME_TEMPLATES = {
    "4th-Hindi lang": "nwl1/4th/Hindi Lang.html",
    "4th-Hindi lit": "nwl1/4th/Hindi Lit.html",
    "4th-English lang": "nwl1/4th/English Lang.html",
    "4th-English lit": "nwl1/4th/English Lit.html",
    "4th-Maths": "nwl1/4th/Maths.html",
    "4th-Science": "nwl1/4th/Science.html",
    "4th-SST": "nwl1/4th/SST.html",
    "4th-SCQPs": "nwl1/4th/SCQPs.html",
    "4th-PYQs": "nwl1/4th/PYQs.html",
}
THIRD_HOME_TEMPLATES = {
    "3rd-Hindi lang": "nwl1/3rd/Hindi Lang.html",
    "3rd-Hindi lit": "nwl1/3rd/Hindi Lit.html",
    "3rd-English lang": "nwl1/3rd/English Lang.html",
    "3rd-English lit": "nwl1/3rd/English Lit.html",
    "3rd-Maths": "nwl1/3rd/Maths.html",
    "3rd-Science": "nwl1/3rd/Science.html",
    "3rd-SST": "nwl1/3rd/SST.html",
    "3rd-SCQPs": "nwl1/3rd/SCQPs.html",
    "3rd-PYQs": "nwl1/3rd/PYQs.html",
}
SECOND_HOME_TEMPLATES = {
    "2nd-Hindi lang": "nwl1/2nd/Hindi Lang.html",
    "2nd-Hindi lit": "nwl1/2nd/Hindi Lit.html",
    "2nd-English lang": "nwl1/2nd/English Lang.html",
    "2nd-English lit": "nwl1/2nd/English Lit.html",
    "2nd-Maths": "nwl1/2nd/Maths.html",
    "2nd-Science": "nwl1/2nd/Science.html",
    "2nd-SST": "nwl1/2nd/SST.html",
    "2nd-SCQPs": "nwl1/2nd/SCQPs.html",
    "2nd-PYQs": "nwl1/2nd/PYQs.html",
}
FIRST_HOME_TEMPLATES = {
    "1st-Hindi lang": "nwl1/1st/Hindi Lang.html",
    "1st-Hindi lit": "nwl1/1st/Hindi Lit.html",
    "1st-English lang": "nwl1/1st/English Lang.html",
    "1st-English lit": "nwl1/1st/English Lit.html",
    "1st-Maths": "nwl1/1st/Maths.html",
    "1st-Science": "nwl1/1st/Science.html",
    "1st-SST": "nwl1/1st/SST.html",
    "1st-SCQPs": "nwl1/1st/SCQPs.html",
    "1st-PYQs": "nwl1/1st/PYQs.html",
}

def index(request):
    return render(request, "nwl1/index.html")


def class_home(request, level):
    return render(request, CLASS_HOME_TEMPLATES[level])


def ninth_home(request, level):
    return render(request, NINTH_HOME_TEMPLATES[level])


def tenth_page(request, page_path):
    template_root = Path(__file__).resolve().parent / "templates" / "nwl1" / "10th"
    requested_path = PurePosixPath(page_path)
    if (
        requested_path.is_absolute()
        or "\\" in page_path
        or any(part in {"", ".", ".."} for part in requested_path.parts)
        or requested_path.suffix.lower() != ".html"
    ):
        raise Http404

    template_path = (template_root / Path(*requested_path.parts)).resolve()
    if template_root.resolve() not in template_path.parents or not template_path.is_file():
        raise Http404

    template_name = template_path.relative_to(template_root.parent.parent).as_posix()
    return render(request, template_name)


def tenth_pdf(request, file_path):
    file_root = Path(__file__).resolve().parent / "templates" / "nwl1" / "10th" / "PYQ"
    requested_path = PurePosixPath(file_path)
    if (
        requested_path.is_absolute()
        or "\\" in file_path
        or any(part in {"", ".", ".."} for part in requested_path.parts)
        or requested_path.suffix.lower() != ".pdf"
    ):
        raise Http404

    resolved_root = file_root.resolve()
    pdf_path = (resolved_root / Path(*requested_path.parts)).resolve()
    if resolved_root not in pdf_path.parents or not pdf_path.is_file():
        raise Http404

    return FileResponse(pdf_path.open("rb"), content_type="application/pdf")


def eleventh_page(request, page_path):
    template_root = Path(__file__).resolve().parent / "templates" / "nwl1" / "11th"
    requested_path = PurePosixPath(page_path)
    if (
        requested_path.is_absolute()
        or "\\" in page_path
        or any(part in {"", ".", ".."} for part in requested_path.parts)
        or requested_path.suffix.lower() != ".html"
    ):
        raise Http404

    template_path = (template_root / Path(*requested_path.parts)).resolve()
    if template_root.resolve() not in template_path.parents or not template_path.is_file():
        raise Http404

    template_name = template_path.relative_to(template_root.parent.parent).as_posix()
    return render(request, template_name)


def eleventh_pdf(request, file_path):
    file_root = Path(__file__).resolve().parent / "templates" / "nwl1" / "11th" / "PDFs"
    requested_path = PurePosixPath(file_path)
    if (
        requested_path.is_absolute()
        or "\\" in file_path
        or any(part in {"", ".", ".."} for part in requested_path.parts)
        or requested_path.suffix.lower() != ".pdf"
    ):
        raise Http404

    resolved_root = file_root.resolve()
    pdf_path = (resolved_root / Path(*requested_path.parts)).resolve()
    if resolved_root not in pdf_path.parents or not pdf_path.is_file():
        raise Http404

    return FileResponse(pdf_path.open("rb"), content_type="application/pdf")


def class_page(request, grade, page_path):
    template_root = Path(__file__).resolve().parent / "templates" / "nwl1" / grade
    requested_path = PurePosixPath(page_path)
    if (
        grade not in {"12th", "1st", "2nd", "3rd", "4th", "5th", "6th", "7th", "8th"}
        or requested_path.is_absolute()
        or "\\" in page_path
        or any(part in {"", ".", ".."} for part in requested_path.parts)
        or requested_path.suffix.lower() != ".html"
    ):
        raise Http404

    template_path = (template_root / Path(*requested_path.parts)).resolve()
    if template_root.resolve() not in template_path.parents or not template_path.is_file():
        raise Http404

    template_name = template_path.relative_to(template_root.parent.parent).as_posix()
    return render(request, template_name)


def class_pdf(request, grade, file_path):
    if grade != "12th":
        raise Http404

    file_root = Path(__file__).resolve().parent / "templates" / "nwl1" / grade / "PDFs"
    requested_path = PurePosixPath(file_path)
    if (
        requested_path.is_absolute()
        or "\\" in file_path
        or any(part in {"", ".", ".."} for part in requested_path.parts)
        or requested_path.suffix.lower() != ".pdf"
    ):
        raise Http404

    resolved_root = file_root.resolve()
    pdf_path = (resolved_root / Path(*requested_path.parts)).resolve()
    if resolved_root not in pdf_path.parents or not pdf_path.is_file():
        raise Http404

    return FileResponse(pdf_path.open("rb"), content_type="application/pdf")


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
