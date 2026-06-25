"""
Dashboard - Tableau de bord et vues front office
"""
from django.shortcuts import render
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import TemplateView
from django.db.models import Sum, Count
from django.utils import timezone
from datetime import timedelta


class AccueilView(TemplateView):
    template_name = 'front/accueil.html'


class AProposView(TemplateView):
    template_name = 'front/a_propos.html'


class VelosPublicView(TemplateView):
    template_name = 'front/velos.html'


class TarifsView(TemplateView):
    template_name = 'front/tarifs.html'


class CommentView(TemplateView):
    template_name = 'front/comment.html'


class FAQView(TemplateView):
    template_name = 'front/faq.html'


class ContactView(TemplateView):
    template_name = 'front/contact.html'


class DashboardView(LoginRequiredMixin, TemplateView):
    template_name = 'dashboard/index.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        from apps.velos.models import Velo
        from apps.livreurs.models import Livreur
        from apps.reservations.models import Reservation, Location
        from apps.paiements.models import Paiement

        aujourd_hui = timezone.now().date()
        debut_mois = aujourd_hui.replace(day=1)

        ctx.update({
            # Flotte
            'total_velos': Velo.objects.count(),
            'velos_disponibles': Velo.objects.filter(statut='disponible').count(),
            'velos_loues': Velo.objects.filter(statut='loue').count(),
            'velos_maintenance': Velo.objects.filter(statut='maintenance').count(),
            'taux_utilisation': self._taux_utilisation(),

            # Livreurs
            'total_livreurs': Livreur.objects.count(),
            'livreurs_actifs': Livreur.objects.filter(statut='actif').count(),
            'livreurs_suspendus': Livreur.objects.filter(statut='suspendu').count(),

            # Réservations
            'reservations_en_attente': Reservation.objects.filter(statut='en_attente').count(),
            'locations_en_cours': Location.objects.filter(statut='en_cours').count(),

            # Finances
            'revenus_mois': Paiement.objects.filter(
                date_paiement__date__gte=debut_mois,
                statut='confirme'
            ).aggregate(total=Sum('montant'))['total'] or 0,

            'revenus_jour': Paiement.objects.filter(
                date_paiement__date=aujourd_hui,
                statut='confirme'
            ).aggregate(total=Sum('montant'))['total'] or 0,

            # Dernières activités
            'dernieres_reservations': Reservation.objects.select_related(
                'livreur', 'velo'
            ).order_by('-date_demande')[:5],

            'dernieres_maintenances': [],
        })
        return ctx

    def _taux_utilisation(self):
        from apps.velos.models import Velo
        total = Velo.objects.count()
        if total == 0:
            return 0
        loues = Velo.objects.filter(statut='loue').count()
        return round((loues / total) * 100)
