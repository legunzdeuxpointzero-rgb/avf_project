"""
Module Vélos / Flotte - Immatriculation et gestion
"""
import qrcode
import io
from django.db import models
from django.core.files import File
from apps.livreurs.models import Commune


class Velo(models.Model):
    STATUT_CHOICES = [
        ('disponible', 'Disponible'),
        ('loue', 'Loué'),
        ('maintenance', 'En maintenance'),
        ('hors_service', 'Hors service'),
    ]

    ETAT_CHOICES = [
        ('neuf', 'Neuf'),
        ('bon', 'Bon état'),
        ('use', 'Usé'),
        ('mauvais', 'Mauvais état'),
    ]

    # Immatriculation automatique : AVF-COM-XXXX
    numero_avf = models.CharField(max_length=20, unique=True, blank=True)
    commune = models.ForeignKey(Commune, on_delete=models.PROTECT)
    marque = models.CharField(max_length=100)
    modele = models.CharField(max_length=100)
    couleur = models.CharField(max_length=50)
    date_achat = models.DateField()
    prix_achat = models.DecimalField(max_digits=10, decimal_places=0)
    etat = models.CharField(max_length=20, choices=ETAT_CHOICES, default='neuf')
    statut = models.CharField(max_length=20, choices=STATUT_CHOICES, default='disponible')
    qr_code = models.ImageField(upload_to='qrcodes/', blank=True, null=True)
    description = models.TextField(blank=True)
    date_creation = models.DateTimeField(auto_now_add=True)
    date_modification = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Vélo'
        verbose_name_plural = 'Vélos'
        ordering = ['numero_avf']

    def save(self, *args, **kwargs):
        # Génération automatique du numéro AVF
        if not self.numero_avf:
            self.numero_avf = self._generer_numero()
        super().save(*args, **kwargs)
        # Génération du QR code après sauvegarde
        if not self.qr_code:
            self._generer_qr_code()

    def _generer_numero(self):
        """Format : AVF-COD-XXXX"""
        code_commune = self.commune.code.upper()
        dernier = Velo.objects.filter(
            commune=self.commune
        ).count() + 1
        return f"AVF-{code_commune}-{str(dernier).zfill(4)}"

    def _generer_qr_code(self):
        """Génère un QR code unique pour ce vélo"""
        url = f"https://avf.ci/velos/scan/{self.numero_avf}/"
        qr = qrcode.QRCode(version=1, box_size=10, border=4)
        qr.add_data(url)
        qr.make(fit=True)
        img = qr.make_image(fill_color="#2D0B57", back_color="white")
        buffer = io.BytesIO()
        img.save(buffer, format='PNG')
        filename = f"qr_{self.numero_avf}.png"
        self.qr_code.save(filename, File(buffer), save=True)

    def __str__(self):
        return f"{self.numero_avf} - {self.marque} {self.modele}"

    @property
    def est_disponible(self):
        return self.statut == 'disponible'


class HistoriqueVelo(models.Model):
    """Historique complet de chaque vélo"""
    velo = models.ForeignKey(Velo, on_delete=models.CASCADE, related_name='historique')
    action = models.CharField(max_length=200)
    date = models.DateTimeField(auto_now_add=True)
    effectue_par = models.ForeignKey(
        'accounts.User', on_delete=models.SET_NULL, null=True
    )
    details = models.TextField(blank=True)

    class Meta:
        ordering = ['-date']

    def __str__(self):
        return f"{self.velo.numero_avf} - {self.action}"
