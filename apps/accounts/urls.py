from django.urls import path
from . import views

app_name = 'accounts'

urlpatterns = [
    path('connexion/', views.ConnexionView.as_view(), name='connexion'),
    path('deconnexion/', views.deconnexion, name='deconnexion'),
    path('inscription/', views.InscriptionView.as_view(), name='inscription'),
    path('mot-de-passe/reinitialiser/', views.ReinitialisationMotDePasseView.as_view(), name='reinitialiser_mdp'),
    path('profil/', views.ProfilView.as_view(), name='profil'),
]
