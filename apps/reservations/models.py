"""
Module Réservations et Locations
"""
from django.db import models
from django.utils import timezone
from apps.livreurs.models import Livreur
from apps.velos.models import Velo


class Reservation(models.Model):
    STATUT_CHOICES = [
        ('en_attente', 'En attente'),
        ('validee', 'Validée'),
        ('annulee', 'Annulée'),
        ('expiree', 'Expirée'),
    ]

    livreur = models.ForeignKey(Livreur, on_delete=models.CASCADE, related_name='reservations')
    velo = models.ForeignKey(Velo, on_delete=models.CASCADE, related_name='reservations')
    date_debut = models.DateField()
    date_fin = models.DateField()
    statut = models.CharField(max_length=20, choices=STATUT_CHOICES, default='en_attente')
    montant_estime = models.DecimalField(max_digits=10, decimal_places=0, default=0)
    date_demande = models.DateTimeField(auto_now_add=True)
    date_validation = models.DateTimeField(blank=True, null=True)
    valide_par = models.ForeignKey(
        'accounts.User', on_delete=models.SET_NULL, null=True, blank=True
    )
    notes = models.TextField(blank=True)

    class Meta:
        verbose_name = 'Réservation'
        verbose_name_plural = 'Réservations'
        ordering = ['-date_demande']

    def __str__(self):
        return f"Réservation #{self.pk} - {self.livreur.nom_complet} / {self.velo.numero_avf}"

    @property
    def duree_jours(self):
        return (self.date_fin - self.date_debut).days + 1


class Location(models.Model):
    STATUT_CHOICES = [
        ('en_cours', 'En cours'),
        ('terminee', 'Terminée'),
        ('litige', 'En litige'),
    ]

    reservation = models.OneToOneField(
        Reservation, on_delete=models.CASCADE, related_name='location',
        blank=True, null=True
    )
    velo = models.ForeignKey(Velo, on_delete=models.CASCADE, related_name='locations')
    livreur = models.ForeignKey(Livreur, on_delete=models.CASCADE, related_name='locations')
    date_debut = models.DateTimeField()
    date_fin_prevue = models.DateField()
    date_fin_reelle = models.DateTimeField(blank=True, null=True)
    montant_total = models.DecimalField(max_digits=10, decimal_places=0)
    statut = models.CharField(max_length=20, choices=STATUT_CHOICES, default='en_cours')
    etat_depart = models.TextField(blank=True)
    etat_retour = models.TextField(blank=True)
    cree_par = models.ForeignKey(
        'accounts.User', on_delete=models.SET_NULL, null=True
    )

    class Meta:
        verbose_name = 'Location'
        verbose_name_plural = 'Locations'
        ordering = ['-date_debut']

    def __str__(self):
        return f"Location #{self.pk} - {self.livreur.nom_complet}"

    def cloturer(self):
        self.statut = 'terminee'
        self.date_fin_reelle = timezone.now()
        self.velo.statut = 'disponible'
        self.velo.save()
        self.save()
