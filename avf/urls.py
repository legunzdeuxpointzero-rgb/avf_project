"""
AVF - URL Configuration principale
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # Admin Django
    path('admin/', admin.site.urls),

    # Front office (site public)
    path('', include('apps.dashboard.urls_front')),

    # Authentification
    path('auth/', include('apps.accounts.urls')),
    path('auth/', include('allauth.urls')),

    # Back office - Dashboard
    path('dashboard/', include('apps.dashboard.urls')),

    # Back office - Livreurs
    path('livreurs/', include('apps.livreurs.urls')),

    # Back office - Vélos / Flotte
    path('velos/', include('apps.velos.urls')),

    # Back office - Réservations
    path('reservations/', include('apps.reservations.urls')),

    # Back office - Paiements
    path('paiements/', include('apps.paiements.urls')),

    # Back office - Maintenance
    path('maintenance/', include('apps.maintenance.urls')),

    # API REST
    path('api/', include([
        path('livreurs/', include('apps.livreurs.api_urls')),
        path('velos/', include('apps.velos.api_urls')),
        path('reservations/', include('apps.reservations.api_urls')),
        path('paiements/', include('apps.paiements.api_urls')),
        path('dashboard/', include('apps.dashboard.api_urls')),
    ])),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
