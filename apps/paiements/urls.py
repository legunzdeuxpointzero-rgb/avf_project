from django.urls import path
from . import views

app_name = 'paiements'

urlpatterns = [
    path('', views.PaiementListView.as_view(), name='liste'),
]
