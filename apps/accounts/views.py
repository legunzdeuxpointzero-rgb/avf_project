from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import CreateView, UpdateView, TemplateView
from django.contrib import messages
from django.urls import reverse_lazy
from .models import User
from .forms import ConnexionForm, InscriptionForm, ProfilForm


class ConnexionView(TemplateView):
    template_name = 'registration/connexion.html'

    def post(self, request):
        form = ConnexionForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']
            user = authenticate(request, username=email, password=password)
            if user:
                login(request, user)
                messages.success(request, f'Bienvenue, {user.first_name} !')
                return redirect('dashboard:index')
            else:
                messages.error(request, 'Email ou mot de passe incorrect.')
        return render(request, self.template_name, {'form': form})

    def get(self, request):
        if request.user.is_authenticated:
            return redirect('dashboard:index')
        return render(request, self.template_name, {'form': ConnexionForm()})


def deconnexion(request):
    logout(request)
    messages.info(request, 'Vous avez été déconnecté.')
    return redirect('front:accueil')


class InscriptionView(CreateView):
    template_name = 'registration/inscription.html'
    form_class = InscriptionForm
    success_url = reverse_lazy('accounts:connexion')

    def form_valid(self, form):
        response = super().form_valid(form)
        messages.success(self.request, 'Compte créé ! Vous pouvez maintenant vous connecter.')
        return response


class ReinitialisationMotDePasseView(TemplateView):
    template_name = 'registration/reinitialiser_mdp.html'


class ProfilView(LoginRequiredMixin, UpdateView):
    model = User
    form_class = ProfilForm
    template_name = 'registration/profil.html'
    success_url = reverse_lazy('accounts:profil')

    def get_object(self):
        return self.request.user

    def form_valid(self, form):
        messages.success(self.request, 'Profil mis à jour.')
        return super().form_valid(form)
