from django.contrib import admin
from .models import Categorie, Annonce
# Register your models here.

admin.site.register(Categorie)

class AnnonceAdmin(admin.ModelAdmin):
    list_display = ('titre', 'prix', 'statut', 'categorie')
    search_fields = ('titre', 'categorie')
    list_filter = ('statut', 'categorie')

admin.site.register(Annonce, AnnonceAdmin)