from django.contrib import admin
from .models import Paiement

@admin.register(Paiement)
class PaiementAdmin(admin.ModelAdmin):
    list_display = ['reference', 'livreur', 'montant', 'mode_paiement', 'statut', 'date_paiement']
    list_filter = ['statut', 'mode_paiement']
    search_fields = ['reference', 'livreur__nom']
    readonly_fields = ['reference']
