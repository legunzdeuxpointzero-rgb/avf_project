from django.urls import path
from . import api_views

urlpatterns = [
    path('', api_views.VeloListAPIView.as_view(), name='api_velos'),
    path('<int:pk>/', api_views.VeloDetailAPIView.as_view(), name='api_velo_detail'),
    path('disponibles/', api_views.VelosDisponiblesAPIView.as_view(), name='api_velos_dispo'),
]
