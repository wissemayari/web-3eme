from django.urls import path

from . import views

urlpatterns = [
    # Partie IV
    path('bonjour/<str:classe>/', views.bonjour, name='bonjour'),
    path('medecins/<int:doctor_id>/', views.DetailMedecin, name='detail_medecin'),
    path('<int:patient_id>/<int:rdv_id>/', views.DetailRdv, name='detail_rdv'),

    # Partie V
    path('medecins/', views.ListMedecin.as_view(), name='liste_medecins'),
    path('patients/', views.ListPatient.as_view(), name='liste_patients'),
    path('<int:patient_id>/', views.MesRdv, name='mes_rdv'),
    path('<int:patient_id>/<int:rdv_id>/modifier/', views.UpdateRdv.as_view(), name='update_rdv'),
    path('<int:patient_id>/<int:rdv_id>/annuler/', views.AnnulerRdv, name='annuler_rdv'),
    path('<int:patient_id>/<int:rdv_id>/supprimer/', views.DeleteRdv.as_view(), name='delete_rdv'),
]
