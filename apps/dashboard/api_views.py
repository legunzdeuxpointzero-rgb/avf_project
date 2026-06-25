from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.db.models import Sum
from django.utils import timezone


class StatistiquesAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        from apps.velos.models import Velo
        from apps.livreurs.models import Livreur
        from apps.paiements.models import Paiement

        aujourd_hui = timezone.now().date()
        debut_mois = aujourd_hui.replace(day=1)

        data = {
            'velos': {
                'total': Velo.objects.count(),
                'disponibles': Velo.objects.filter(statut='disponible').count(),
                'loues': Velo.objects.filter(statut='loue').count(),
                'maintenance': Velo.objects.filter(statut='maintenance').count(),
            },
            'livreurs': {
                'total': Livreur.objects.count(),
                'actifs': Livreur.objects.filter(statut='actif').count(),
            },
            'finances': {
                'revenus_mois': float(
                    Paiement.objects.filter(
                        date_paiement__date__gte=debut_mois,
                        statut='confirme'
                    ).aggregate(total=Sum('montant'))['total'] or 0
                ),
            }
        }
        return Response(data)
