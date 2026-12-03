from django.urls import path, re_path
from . import views

app_name = "appointment"

urlpatterns = [
    # Question 5 : rendez-vous selon le statut (regex)
    re_path(r"^rendez-vous/(?P<status>en-attente|confirme|annule)/$", views.ListRdvStatut, name="rdv_statut"),
    # Tableau "MesRdv" d'un patient
    path("<int:patient_id>/", views.MesRdv, name="mes_rdv"),
    # Question 7 : détail d'un rendez-vous d'un patient
    path("<int:patient_id>/<int:rdv_id>/", views.DetailRdv, name="detail_rdv"),
]