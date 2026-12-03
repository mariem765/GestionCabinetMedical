from django.http import Http404, HttpResponse
from django.shortcuts import render

from .models import Doctor


def index(request):
    return HttpResponse("Bienvenue au Cabinet Médical")


def affiche(request):
    return render(request, "affiche.html")


# Question 2 : Bonjour <classe>
def bonjour(request, classe):
    return HttpResponse(f"Bonjour {classe}")


# Question 3 : liste des médecins triés par username
def ListMedecin(request):
    medecins = Doctor.objects.all().order_by("username")
    context = {"medecins": medecins}
    return render(request, "liste_medecins.html", context)


# Question 4 : détail d'un médecin (404 s'il n'existe pas)
def DetailMedecin(request, id):
    try:
        medecin = Doctor.objects.get(id=id)
    except Doctor.DoesNotExist:
        raise Http404("Ce médecin n'existe pas")
    context = {
        "medecin": medecin,
        "rendez_vous": medecin.appointments.all(),
    }
    return render(request, "detail_medecin.html", context)