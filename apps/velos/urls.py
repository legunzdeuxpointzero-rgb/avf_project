from django.urls import path
from . import views

app_name = 'velos'

urlpatterns = [
    path('', views.VeloListView.as_view(), name='liste'),
    path('ajouter/', views.VeloCreateView.as_view(), name='ajouter'),
    path('<int:pk>/', views.VeloDetailView.as_view(), name='detail'),
    path('<int:pk>/modifier/', views.VeloUpdateView.as_view(), name='modifier'),
    path('scan/<str:numero_avf>/', views.VeloScanView.as_view(), name='scan'),
    path('<int:pk>/qrcode/', views.telecharger_qrcode, name='qrcode'),
]
