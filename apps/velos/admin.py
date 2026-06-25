from django.contrib import admin
from .models import Velo, HistoriqueVelo


@admin.register(Velo)
class VeloAdmin(admin.ModelAdmin):
    list_display = ['numero_avf', 'marque', 'modele', 'commune', 'statut', 'etat', 'date_achat']
    list_filter = ['statut', 'etat', 'commune', 'marque']
    search_fields = ['numero_avf', 'marque', 'modele']
    readonly_fields = ['numero_avf', 'qr_code', 'date_creation', 'date_modification']
    ordering = ['numero_avf']


@admin.register(HistoriqueVelo)
class HistoriqueVeloAdmin(admin.ModelAdmin):
    list_display = ['velo', 'action', 'date', 'effectue_par']
    list_filter = ['velo']
    readonly_fields = ['date']
