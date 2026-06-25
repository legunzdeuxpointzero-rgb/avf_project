from django.views.generic import ListView
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Paiement

class PaiementListView(LoginRequiredMixin, ListView):
    model = Paiement
    template_name = 'paiements/liste.html'
    context_object_name = 'paiements'
