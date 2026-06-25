from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from .models import Velo
from .serializers import VeloSerializer


class VeloListAPIView(generics.ListCreateAPIView):
    queryset = Velo.objects.select_related('commune').all()
    serializer_class = VeloSerializer
    permission_classes = [IsAuthenticated]


class VeloDetailAPIView(generics.RetrieveUpdateAPIView):
    queryset = Velo.objects.all()
    serializer_class = VeloSerializer
    permission_classes = [IsAuthenticated]


class VelosDisponiblesAPIView(generics.ListAPIView):
    queryset = Velo.objects.filter(statut='disponible').select_related('commune')
    serializer_class = VeloSerializer
    permission_classes = [IsAuthenticated]
