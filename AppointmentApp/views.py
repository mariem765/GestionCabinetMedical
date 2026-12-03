from django.http import Http404
from django.shortcuts import get_object_or_404, render

from AccountApp.models import Patient
from .models import Appointment

# Le statut dans l'URL -> la valeur enregistrée dans la base
STATUTS = {
    "en-attente": Appointment.Status.PENDING,
    "confirme": Appointment.Status.CONFIRMED,
    "annule": Appointment.Status.CANCELLED,
}


# Question 5 : liste des rendez-vous selon le statut
def ListRdvStatut(request, status):
    rendez_vous = Appointment.objects.filter(status=STATUTS[status])
    context = {"rendez_vous": rendez_vous, "status": status}
    return render(request, "rdv_statut.html", context)


# Tableau "MesRdv" : tous les rendez-vous d'un patient
def MesRdv(request, patient_id):
    patient = get_object_or_404(Patient, id=patient_id)
    context = {"patient": patient, "rendez_vous": patient.appointments.all()}
    return render(request, "mes_rdv.html", context)


# Question 7 : détail d'un rendez-vous du patient
def DetailRdv(request, patient_id, rdv_id):
    try:
        # patient_id dans le filtre : 404 si le rdv n'appartient pas à ce patient
        rdv = Appointment.objects.get(id=rdv_id, patient_id=patient_id)
    except Appointment.DoesNotExist:
        raise Http404("Rendez-vous introuvable pour ce patient")
    return render(request, "detail_rdv.html", {"rdv": rdv})