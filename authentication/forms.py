from django.contrib.auth.forms import UserCreationForm
from .models import Utilisateurs
from django import forms

class InscriptionForm(UserCreationForm):
    ROLE_CHOIX = [
        ('client', 'Client'),
        ('admin', 'Admin'),
    ]
    
    role = forms.ChoiceField(choices=ROLE_CHOIX,label='Role')

    class Meta:
        model = Utilisateurs
        fields = ['username', 'password1', 'password2', 'role', 'telephone']