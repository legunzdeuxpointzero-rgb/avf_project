from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from .models import Livreur
from .serializers import LivreurSerializer


class LivreurListAPIView(generics.ListCreateAPIView):
    queryset = Livreur.objects.select_related('commune').all()
    serializer_class = LivreurSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        qs = super().get_queryset()
        statut = self.request.query_params.get('statut')
        if statut:
            qs = qs.filter(statut=statut)
        return qs


class LivreurDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Livreur.objects.all()
    serializer_class = LivreurSerializer
    permission_classes = [IsAuthenticated]
