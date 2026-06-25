from rest_framework import serializers
from .models import Velo


class VeloSerializer(serializers.ModelSerializer):
    commune_nom = serializers.CharField(source='commune.nom', read_only=True)
    statut_display = serializers.CharField(source='get_statut_display', read_only=True)

    class Meta:
        model = Velo
        fields = [
            'id', 'numero_avf', 'marque', 'modele', 'couleur',
            'commune', 'commune_nom', 'statut', 'statut_display',
            'etat', 'date_achat', 'est_disponible'
        ]
        read_only_fields = ['numero_avf']
