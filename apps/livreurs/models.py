"""
Module Livreurs - Gestion des livreurs AVF
"""
from django.db import models
from apps.accounts.models import User


class Commune(models.Model):
    nom = models.CharField(max_length=100)
    code = models.CharField(max_length=10, unique=True)

    class Meta:
        verbose_name = 'Commune'
        ordering = ['nom']

    def __str__(self):
        return self.nom


class Livreur(models.Model):
    STATUT_CHOICES = [
        ('actif', 'Actif'),
        ('suspendu', 'Suspendu'),
        ('en_attente', 'En attente de validation'),
        ('inactif', 'Inactif'),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='livreur_profile')
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    telephone = models.CharField(max_length=20)
    telephone_urgence = models.CharField(max_length=20, blank=True)
    email = models.EmailField(unique=True)
    date_naissance = models.DateField()
    cni = models.CharField(max_length=20, unique=True, verbose_name='Numéro CNI')
    photo_cni = models.ImageField(upload_to='cni/', blank=True, null=True)
    photo = models.ImageField(upload_to='livreurs/photos/', blank=True, null=True)
    adresse = models.TextField()
    commune = models.ForeignKey(Commune, on_delete=models.PROTECT)
    statut = models.CharField(max_length=20, choices=STATUT_CHOICES, default='en_attente')
    date_inscription = models.DateTimeField(auto_now_add=True)
    date_validation = models.DateTimeField(blank=True, null=True)
    notes = models.TextField(blank=True)

    class Meta:
        verbose_name = 'Livreur'
        verbose_name_plural = 'Livreurs'
        ordering = ['-date_inscription']

    def __str__(self):
        return f"{self.prenom} {self.nom} ({self.cni})"

    @property
    def nom_complet(self):
        return f"{self.prenom} {self.nom}"

    @property
    def est_actif(self):
        return self.statut == 'actif'

    def suspendre(self):
        self.statut = 'suspendu'
        self.save()

    def activer(self):
        self.statut = 'actif'
        self.save()
