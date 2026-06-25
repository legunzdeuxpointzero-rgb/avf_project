"""
Module Maintenance - Suivi des révisions et réparations
"""
from django.db import models
from apps.velos.models import Velo


class TypeMaintenance(models.Model):
    nom = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    periodicite_jours = models.IntegerField(default=7, help_text="Fréquence en jours")

    def __str__(self):
        return self.nom


class Maintenance(models.Model):
    TYPE_CHOICES = [
        ('revision', 'Révision'),
        ('reparation', 'Réparation'),
        ('remplacement', 'Remplacement de pièce'),
        ('nettoyage', 'Nettoyage'),
    ]

    STATUT_CHOICES = [
        ('planifiee', 'Planifiée'),
        ('en_cours', 'En cours'),
        ('terminee', 'Terminée'),
        ('annulee', 'Annulée'),
    ]

    velo = models.ForeignKey(Velo, on_delete=models.CASCADE, related_name='maintenances')
    type_maintenance = models.CharField(max_length=30, choices=TYPE_CHOICES)
    date_planifiee = models.DateField()
    date_realisation = models.DateField(blank=True, null=True)
    cout = models.DecimalField(max_digits=10, decimal_places=0, default=0)
    description = models.TextField()
    pieces_remplacees = models.TextField(blank=True)
    statut = models.CharField(max_length=20, choices=STATUT_CHOICES, default='planifiee')
    technicien = models.CharField(max_length=100, blank=True)
    effectuee_par = models.ForeignKey(
        'accounts.User', on_delete=models.SET_NULL, null=True
    )
    date_creation = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Maintenance'
        verbose_name_plural = 'Maintenances'
        ordering = ['-date_planifiee']

    def __str__(self):
        return f"{self.velo.numero_avf} - {self.get_type_maintenance_display()} ({self.date_planifiee})"
