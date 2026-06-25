from django.contrib import admin
from .models import Livreur, Commune


@admin.register(Commune)
class CommuneAdmin(admin.ModelAdmin):
    list_display = ['nom', 'code']
    search_fields = ['nom', 'code']


@admin.register(Livreur)
class LivreurAdmin(admin.ModelAdmin):
    list_display = ['nom_complet', 'telephone', 'email', 'commune', 'statut', 'date_inscription']
    list_filter = ['statut', 'commune']
    search_fields = ['nom', 'prenom', 'cni', 'email', 'telephone']
    ordering = ['-date_inscription']
    actions = ['suspendre_selectionnes', 'activer_selectionnes']

    def suspendre_selectionnes(self, request, queryset):
        queryset.update(statut='suspendu')
        self.message_user(request, f'{queryset.count()} livreur(s) suspendu(s).')
    suspendre_selectionnes.short_description = 'Suspendre les livreurs sélectionnés'

    def activer_selectionnes(self, request, queryset):
        queryset.update(statut='actif')
        self.message_user(request, f'{queryset.count()} livreur(s) activé(s).')
    activer_selectionnes.short_description = 'Activer les livreurs sélectionnés'
