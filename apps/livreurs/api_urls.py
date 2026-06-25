from django.urls import path
from . import api_views

urlpatterns = [
    path('', api_views.LivreurListAPIView.as_view(), name='api_livreurs'),
    path('<int:pk>/', api_views.LivreurDetailAPIView.as_view(), name='api_livreur_detail'),
]
