from django.urls import path
from . import views

app_name = 'livreurs'

urlpatterns = [
    path('', views.LivreurListView.as_view(), name='liste'),
    path('ajouter/', views.LivreurCreateView.as_view(), name='ajouter'),
    path('<int:pk>/', views.LivreurDetailView.as_view(), name='detail'),
    path('<int:pk>/modifier/', views.LivreurUpdateView.as_view(), name='modifier'),
    path('<int:pk>/supprimer/', views.LivreurDeleteView.as_view(), name='supprimer'),
    path('<int:pk>/suspendre/', views.suspendre_livreur, name='suspendre'),
    path('<int:pk>/activer/', views.activer_livreur, name='activer'),
]
