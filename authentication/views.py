from django.shortcuts import redirect, render
from django.contrib.auth import logout,login, authenticate
from django.contrib import messages
from django.contrib.auth.models import Group
from .forms import InscriptionForm

def connexion(request):
    if request.user.is_authenticated:
        return redirect('liste_annonces')
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)

            if request.GET.get('next'):
                return redirect(request.GET.get('next'))
            
            return redirect('liste_annonces')
            
        else:
            messages.error(request, "Nom d'utilisateur ou mot de passe incorrect.")
    return render(request, 'connexion.html')

def deconnexion(request):
    logout(request)
    return redirect('connexion')

def inscription(request):
    if request.user.is_authenticated:
        return redirect('liste_annonces')
    
    if request.method == 'POST':
        form = InscriptionForm(request.POST)
        if form.is_valid():
            user = form.save()
            role = form.cleaned_data.get('role')

            if role == 'client':
                client_groupe = Group.objects.get(name='clients')
                user.groups.add(client_groupe)
            else:
                admin_groupe = Group.objects.get(name='administrateurs')
                user.groups.add(admin_groupe)
            
            return redirect('connexion')
    else:
        form = InscriptionForm()
    return render(request, 'inscription.html', {'form': form})
