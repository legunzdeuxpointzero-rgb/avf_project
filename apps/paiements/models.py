"""
Module Paiements - Gestion financière AVF
"""
from django.db import models
from apps.reservations.models import Location
from apps.livreurs.models import Livreur


class Paiement(models.Model):
    MODE_CHOICES = [
        ('orange_money', 'Orange Money'),
        ('mtn_money', 'MTN Money'),
        ('wave', 'Wave'),
        ('especes', 'Espèces'),
    ]

    STATUT_CHOICES = [
        ('en_attente', 'En attente'),
        ('confirme', 'Confirmé'),
        ('echoue', 'Échoué'),
        ('rembourse', 'Remboursé'),
    ]

    location = models.ForeignKey(
        Location, on_delete=models.CASCADE, related_name='paiements',
        blank=True, null=True
    )
    livreur = models.ForeignKey(Livreur, on_delete=models.CASCADE, related_name='paiements')
    montant = models.DecimalField(max_digits=10, decimal_places=0)
    mode_paiement = models.CharField(max_length=20, choices=MODE_CHOICES)
    statut = models.CharField(max_length=20, choices=STATUT_CHOICES, default='en_attente')
    reference = models.CharField(max_length=100, blank=True, unique=True)
    numero_transaction = models.CharField(max_length=100, blank=True)
    date_paiement = models.DateTimeField(auto_now_add=True)
    confirme_par = models.ForeignKey(
        'accounts.User', on_delete=models.SET_NULL, null=True, blank=True
    )
    notes = models.TextField(blank=True)

    class Meta:
        verbose_name = 'Paiement'
        verbose_name_plural = 'Paiements'
        ordering = ['-date_paiement']

    def save(self, *args, **kwargs):
        if not self.reference:
            import uuid
            self.reference = f"AVF-PAY-{uuid.uuid4().hex[:8].upper()}"
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.reference} - {self.montant} FCFA ({self.get_mode_paiement_display()})"
