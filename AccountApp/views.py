from django.http import Http404, HttpResponse
from django.shortcuts import render
from django.views.generic import ListView

from .models import Doctor, Patient


def index(request):
    return HttpResponse("Bienvenue au Cabinet Médical")


def affiche(request):
    return render(request, "affiche.html")


def bonjour(request, classe):
    return HttpResponse(f"Bonjour {classe}")


class ListMedecin(ListView):
    model = Doctor
    template_name = "liste_medecins.html"
    context_object_name = "medecins"
    ordering = ["username"]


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


class ListPatient(ListView):
    model = Patient
    template_name = "liste_patients.html"
    context_object_name = "patients"
    ordering = ["last_name"]