from rest_framework import serializers
from .models import Livreur, Commune


class CommuneSerializer(serializers.ModelSerializer):
    class Meta:
        model = Commune
        fields = ['id', 'nom', 'code']


class LivreurSerializer(serializers.ModelSerializer):
    commune = CommuneSerializer(read_only=True)
    nom_complet = serializers.ReadOnlyField()

    class Meta:
        model = Livreur
        fields = [
            'id', 'nom', 'prenom', 'nom_complet', 'telephone', 'email',
            'cni', 'commune', 'statut', 'date_inscription'
        ]
