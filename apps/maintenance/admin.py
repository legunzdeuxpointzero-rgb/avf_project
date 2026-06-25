from django.contrib import admin
from .models import Maintenance, TypeMaintenance

@admin.register(TypeMaintenance)
class TypeMaintenanceAdmin(admin.ModelAdmin):
    list_display = ['nom', 'periodicite_jours']

@admin.register(Maintenance)
class MaintenanceAdmin(admin.ModelAdmin):
    list_display = ['velo', 'type_maintenance', 'date_planifiee', 'cout', 'statut']
    list_filter = ['statut', 'type_maintenance']
    search_fields = ['velo__numero_avf']
