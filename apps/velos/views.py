from django.shortcuts import render, get_object_or_404
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView, DetailView, CreateView, UpdateView, TemplateView
from django.contrib import messages
from django.urls import reverse_lazy
from django.http import FileResponse, Http404
from django.contrib.auth.decorators import login_required
from .models import Velo, HistoriqueVelo


class VeloListView(LoginRequiredMixin, ListView):
    model = Velo
    template_name = 'velos/liste.html'
    context_object_name = 'velos'
    paginate_by = 24

    def get_queryset(self):
        qs = super().get_queryset().select_related('commune')
        q = self.request.GET.get('q', '')
        statut = self.request.GET.get('statut', '')
        commune = self.request.GET.get('commune', '')
        if q:
            qs = qs.filter(numero_avf__icontains=q) | \
                 qs.filter(marque__icontains=q) | \
                 qs.filter(modele__icontains=q)
        if statut:
            qs = qs.filter(statut=statut)
        if commune:
            qs = qs.filter(commune_id=commune)
        return qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        from apps.livreurs.models import Commune
        ctx['statuts'] = Velo.STATUT_CHOICES
        ctx['communes'] = Commune.objects.all()
        ctx['stats'] = {
            'total': Velo.objects.count(),
            'disponibles': Velo.objects.filter(statut='disponible').count(),
            'loues': Velo.objects.filter(statut='loue').count(),
            'maintenance': Velo.objects.filter(statut='maintenance').count(),
        }
        return ctx


class VeloDetailView(LoginRequiredMixin, DetailView):
    model = Velo
    template_name = 'velos/detail.html'
    context_object_name = 'velo'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['historique'] = self.object.historique.all()[:10]
        ctx['locations'] = self.object.locations.select_related('livreur').all()[:5]
        ctx['maintenances'] = self.object.maintenances.all()[:5]
        return ctx


class VeloCreateView(LoginRequiredMixin, CreateView):
    model = Velo
    template_name = 'velos/form.html'
    fields = ['commune', 'marque', 'modele', 'couleur', 'date_achat', 'prix_achat', 'etat', 'description']
    success_url = reverse_lazy('velos:liste')

    def form_valid(self, form):
        messages.success(self.request, 'Vélo immatriculé avec succès.')
        return super().form_valid(form)


class VeloUpdateView(LoginRequiredMixin, UpdateView):
    model = Velo
    template_name = 'velos/form.html'
    fields = ['marque', 'modele', 'couleur', 'etat', 'statut', 'description']

    def get_success_url(self):
        return reverse_lazy('velos:detail', kwargs={'pk': self.object.pk})


class VeloScanView(TemplateView):
    """Vue publique accessible via QR Code"""
    template_name = 'velos/scan.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['velo'] = get_object_or_404(Velo, numero_avf=kwargs['numero_avf'])
        return ctx


@login_required
def telecharger_qrcode(request, pk):
    velo = get_object_or_404(Velo, pk=pk)
    if not velo.qr_code:
        raise Http404("QR Code non disponible")
    return FileResponse(velo.qr_code.open(), content_type='image/png')
