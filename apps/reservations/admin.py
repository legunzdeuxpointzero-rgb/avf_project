from django.contrib import admin
from .models import Reservation, Location

@admin.register(Reservation)
class ReservationAdmin(admin.ModelAdmin):
    list_display = ['id', 'livreur', 'velo', 'date_debut', 'date_fin', 'statut', 'date_demande']
    list_filter = ['statut']
    search_fields = ['livreur__nom', 'velo__numero_avf']

@admin.register(Location)
class LocationAdmin(admin.ModelAdmin):
    list_display = ['id', 'livreur', 'velo', 'date_debut', 'montant_total', 'statut']
    list_filter = ['statut']
