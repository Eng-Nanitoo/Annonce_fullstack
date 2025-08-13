from django.urls import path
from .views import *

urlpatterns = [
    path('', liste_annonces, name='liste_annonces'),
    path('admin/', liste_annonces_admin, name='liste_annonces_admin'),
    path('publier/', publier_annonce, name='publier_annonce'),
    path('utilisateur/', utilisateurs_annonces, name='utilisateurs_annonces'),
    path('categorie/', ajouter_categorie, name='ajouter-categorie'),
]