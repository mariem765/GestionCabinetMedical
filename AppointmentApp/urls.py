from django.urls import path, re_path
from . import views

app_name = "appointment"

urlpatterns = [
   
    path("", views.ListRdv.as_view(), name="liste_rdv"),
   
    path("detail/<int:pk>/", views.DetailRdvGenerique.as_view(), name="detail"),
   
    re_path(r"^rendez-vous/(?P<status>en-attente|confirme|annule)/$", views.ListRdvStatut, name="rdv_statut"),

    path("<int:patient_id>/", views.MesRdv, name="mes_rdv"),
   
    path("<int:patient_id>/nouveau/", views.PrendreRdv.as_view(), name="prendre_rdv"),
   
    path("<int:patient_id>/<int:rdv_id>/", views.DetailRdv, name="detail_rdv"),
    
    path("<int:patient_id>/<int:pk>/modifier/", views.UpdateRdv.as_view(), name="update_rdv"),
   
    path("<int:patient_id>/<int:pk>/annuler/", views.AnnulerRdv, name="annuler_rdv"),
   
    path("<int:patient_id>/<int:pk>/supprimer/", views.DeleteRdv.as_view(), name="delete_rdv"),
]