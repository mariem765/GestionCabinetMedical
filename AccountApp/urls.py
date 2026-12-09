from django.urls import path
from . import views

app_name = "account"

urlpatterns = [
    path("", views.index, name="index"),
    path("affiche", views.affiche, name="affiche"),
    path("bonjour/<str:classe>/", views.bonjour, name="bonjour"),
    path("medecins/", views.ListMedecin.as_view(), name="liste_medecins"),
    path("medecins/<int:id>/", views.DetailMedecin, name="detail_medecin"),
    path("patients/", views.ListPatient.as_view(), name="liste_patients"),
]