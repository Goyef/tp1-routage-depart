from django.http import Http404, HttpResponse
from django.shortcuts import render

from .catalogue import (
    MaterielIntrouvable,
    chercher,
    compter_par_categorie,
    filtrer,
)


def etat(request):
    return HttpResponse("OK", content_type="text/plain")


def catalogue(request):
    q = request.GET.get("q", "")
    return render(
        request,
        "reservations/catalogue.html",
        {
            "titre": "Catalogue",
            "materiels": filtrer(texte=q),
            "categories": compter_par_categorie(),
            "q": q,
        },
    )


def par_categorie(request, categorie):
    categories = compter_par_categorie()
    if categorie not in categories:
        raise Http404

    return render(
        request,
        "reservations/catalogue.html",
        {
            "titre": categorie.capitalize(),
            "materiels": filtrer(categorie=categorie),
            "categories": categories,
            "q": "",
        },
    )


def fiche(request, reference):
    try:
        materiel = chercher(reference)
    except MaterielIntrouvable as exc:
        raise Http404 from exc

    return render(request, "reservations/materiel.html", {"materiel": materiel})
