from django.views.generic import ListView
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Maintenance

class MaintenanceListView(LoginRequiredMixin, ListView):
    model = Maintenance
    template_name = 'maintenance/liste.html'
    context_object_name = 'maintenances'
