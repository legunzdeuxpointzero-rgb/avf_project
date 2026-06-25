from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = ['email', 'first_name', 'last_name', 'role', 'est_actif', 'date_creation']
    list_filter = ['role', 'est_actif']
    search_fields = ['email', 'first_name', 'last_name']
    ordering = ['-date_creation']
    fieldsets = UserAdmin.fieldsets + (
        ('Informations AVF', {'fields': ('role', 'telephone', 'avatar')}),
    )
