from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse, reverse_lazy
from django.views.decorators.http import require_POST
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView

from AccountApp.models import Patient
from .models import Appointment


STATUTS = {
    "en-attente": Appointment.Status.PENDING,
    "confirme": Appointment.Status.CONFIRMED,
    "annule": Appointment.Status.CANCELLED,
}



def ListRdvStatut(request, status):
    rendez_vous = Appointment.objects.filter(status=STATUTS[status])
    context = {"rendez_vous": rendez_vous, "status": status}
    return render(request, "rdv_statut.html", context)



def MesRdv(request, patient_id):
    patient = get_object_or_404(Patient, id=patient_id) 
    rendez_vous = Appointment.objects.filter(patient=patient).order_by("appointment_date")
    context = {"patient": patient, "rendez_vous": rendez_vous}
    return render(request, "mes_rdv.html", context)



def DetailRdv(request, patient_id, rdv_id):
    try:
        
        rdv = Appointment.objects.get(id=rdv_id, patient_id=patient_id)
    except Appointment.DoesNotExist:
        raise Http404("Rendez-vous introuvable pour ce patient")
    return render(request, "detail_rdv.html", {"rdv": rdv})



class UpdateRdv(UpdateView):
    model = Appointment
    fields = ["appointment_date", "reason"]  
    template_name = "rdv_form.html"

    def get_queryset(self):
       
        return Appointment.objects.filter(
            status=Appointment.Status.PENDING,
            patient_id=self.kwargs["patient_id"],
        )

    def get_success_url(self):
        return reverse("appointment:mes_rdv", args=[self.kwargs["patient_id"]])



@require_POST
def AnnulerRdv(request, patient_id, pk):
    rdv = get_object_or_404(Appointment, pk=pk, patient_id=patient_id)
    rdv.status = Appointment.Status.CANCELLED
    rdv.save()
    return redirect("appointment:mes_rdv", patient_id=patient_id)



class DeleteRdv(DeleteView):
    model = Appointment
    template_name = "rdv_confirm_delete.html"
    context_object_name = "rdv"
    success_url = reverse_lazy("account:liste_patients")

    def get_queryset(self):
        return Appointment.objects.filter(patient_id=self.kwargs["patient_id"])



class ListRdv(ListView):
    model = Appointment
    template_name = "liste_rdv.html"
    context_object_name = "rendez_vous"



class DetailRdvGenerique(DetailView):
    model = Appointment
    template_name = "rdv_detail.html"
    context_object_name = "rdv"



class PrendreRdv(CreateView):
    model = Appointment
    fields = ["doctor", "appointment_date", "reason"]
    template_name = "rdv_form.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["patient"] = get_object_or_404(Patient, id=self.kwargs["patient_id"])
        return context

    def form_valid(self, form):
        
        form.instance.patient = get_object_or_404(Patient, id=self.kwargs["patient_id"])
        form.instance.status = Appointment.Status.PENDING  
        return super().form_valid(form)  