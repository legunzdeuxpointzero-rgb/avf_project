from django.urls import path
from . import api_views

urlpatterns = [
    path('stats/', api_views.StatistiquesAPIView.as_view(), name='api_stats'),
]
