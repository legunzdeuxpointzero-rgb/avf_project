# 🚲 AVF – Abidjan Vélo Flotte

Plateforme de gestion de flotte de vélos pour livreurs urbains d'Abidjan.

## Stack technique

- **Backend** : Python 3.13 / Django 5
- **Frontend** : HTML5 + Bootstrap 5 + CSS personnalisé violet/néon
- **Base de données** : SQLite (dev) / PostgreSQL (prod)
- **API** : Django REST Framework + JWT

## Installation rapide

```bash
# 1. Cloner et créer l'environnement virtuel
git clone <repo>
cd avf_project
python -m venv venv
source venv/bin/activate  # Windows : venv\Scripts\activate

# 2. Installer les dépendances
pip install -r requirements.txt

# 3. Configuration
cp .env.example .env
# Modifier .env avec vos paramètres

# 4. Migrations
python manage.py makemigrations
python manage.py migrate

# 5. Données initiales (communes d'Abidjan)
python manage.py loaddata communes

# 6. Superutilisateur
python manage.py createsuperuser

# 7. Lancer le serveur
python manage.py runserver
```

## Accès

| URL | Description |
|-----|-------------|
| http://127.0.0.1:8000/ | Site public |
| http://127.0.0.1:8000/dashboard/ | Back office |
| http://127.0.0.1:8000/admin/ | Admin Django |
| http://127.0.0.1:8000/api/ | API REST |

## Modules

| Module | Status |
|--------|--------|
| Authentification | ✅ Complet |
| Livreurs | ✅ Complet |
| Flotte vélos + QR code | ✅ Complet |
| Réservations | 🔧 En cours |
| Paiements | 🔧 En cours |
| Maintenance | 🔧 En cours |
| Dashboard | ✅ Complet |
| API REST | ✅ Complet |
| GPS (Phase 2) | 📋 Planifié |

## Palette de couleurs

| Couleur | Hex |
|---------|-----|
| Violet principal | `#4E148C` |
| Violet foncé | `#2D0B57` |
| Vert néon | `#57FF00` |
| Vert secondaire | `#7DFF1F` |
| Orange accent | `#FF7A00` |
| Blanc | `#FFFFFF` |

## Format immatriculation

`AVF-{CODE_COMMUNE}-{XXXX}`

Exemples : `AVF-YOP-0001`, `AVF-ADJ-0023`, `AVF-ABJ-0107`
