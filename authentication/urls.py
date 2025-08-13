from django.urls import path
from .views import connexion, deconnexion, inscription

urlpatterns = [
    path('connexion/', connexion, name='connexion'),
    path('deconnexion/', deconnexion, name='deconnexion'),
    path('inscription/', inscription, name='inscription'),
]
