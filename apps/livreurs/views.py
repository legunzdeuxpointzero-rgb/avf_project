from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib import messages
from django.urls import reverse_lazy
from django.contrib.auth.decorators import login_required
from .models import Livreur


class LivreurListView(LoginRequiredMixin, ListView):
    model = Livreur
    template_name = 'livreurs/liste.html'
    context_object_name = 'livreurs'
    paginate_by = 20

    def get_queryset(self):
        qs = super().get_queryset().select_related('commune')
        q = self.request.GET.get('q', '')
        statut = self.request.GET.get('statut', '')
        if q:
            qs = qs.filter(
                nom__icontains=q
            ) | qs.filter(prenom__icontains=q) | qs.filter(cni__icontains=q)
        if statut:
            qs = qs.filter(statut=statut)
        return qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['statuts'] = Livreur.STATUT_CHOICES
        ctx['q'] = self.request.GET.get('q', '')
        ctx['statut_filtre'] = self.request.GET.get('statut', '')
        return ctx


class LivreurDetailView(LoginRequiredMixin, DetailView):
    model = Livreur
    template_name = 'livreurs/detail.html'
    context_object_name = 'livreur'


class LivreurCreateView(LoginRequiredMixin, CreateView):
    model = Livreur
    template_name = 'livreurs/form.html'
    fields = ['nom', 'prenom', 'telephone', 'telephone_urgence', 'email',
              'date_naissance', 'cni', 'photo_cni', 'photo', 'adresse', 'commune', 'notes']
    success_url = reverse_lazy('livreurs:liste')

    def form_valid(self, form):
        messages.success(self.request, 'Livreur ajouté avec succès.')
        return super().form_valid(form)


class LivreurUpdateView(LoginRequiredMixin, UpdateView):
    model = Livreur
    template_name = 'livreurs/form.html'
    fields = ['nom', 'prenom', 'telephone', 'telephone_urgence', 'email',
              'date_naissance', 'cni', 'photo_cni', 'photo', 'adresse', 'commune',
              'statut', 'notes']

    def get_success_url(self):
        return reverse_lazy('livreurs:detail', kwargs={'pk': self.object.pk})

    def form_valid(self, form):
        messages.success(self.request, 'Livreur mis à jour.')
        return super().form_valid(form)


class LivreurDeleteView(LoginRequiredMixin, DeleteView):
    model = Livreur
    template_name = 'livreurs/confirmer_suppression.html'
    success_url = reverse_lazy('livreurs:liste')


@login_required
def suspendre_livreur(request, pk):
    livreur = get_object_or_404(Livreur, pk=pk)
    livreur.suspendre()
    messages.warning(request, f'{livreur.nom_complet} a été suspendu.')
    return redirect('livreurs:detail', pk=pk)


@login_required
def activer_livreur(request, pk):
    livreur = get_object_or_404(Livreur, pk=pk)
    livreur.activer()
    messages.success(request, f'{livreur.nom_complet} a été activé.')
    return redirect('livreurs:detail', pk=pk)
