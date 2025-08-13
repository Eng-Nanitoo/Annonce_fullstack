from django.shortcuts import render
from django.http import HttpResponse
from .models import Annonce,Categorie
from .forms import AnnonceForm, CategorieForm
from django.contrib.auth.decorators import login_required


@login_required
def liste_annonces(request):
    annonces = Annonce.objects.filter(statut='validée')
    return render(request, 'liste_annonces.html', {'annonces': annonces})

@login_required
def liste_annonces_admin(request):
    if request.method == 'POST':
        annonce_id = request.POST['annonce_id']
        statut = request.POST['statut']

        annonce = Annonce.objects.get(pk=annonce_id)

        annonce.statut = statut

        annonce.save()

    annonces = Annonce.objects.filter(statut='en attente')
    return render(request, 'liste_annonces_admin.html', {'annonces': annonces})

@login_required
def publier_annonce(request):
    if request.method == 'POST':
        form = AnnonceForm(request.POST, request.FILES)
        if form.is_valid():
            annonce = form.save()
            annonce.vendeur = request.user
            annonce.save()
            return render(request, 'publier_annonce.html', {'form': form, 'success': True})
    else:
        form = AnnonceForm()
    return render(request, 'publier_annonce.html', {'form': form})

@login_required
def utilisateurs_annonces(request):
    annonces = Annonce.objects.filter(vendeur=request.user)
    return render(request,'utilisateurs_annonces.html',{'annonces':annonces})


@login_required
def ajouter_categorie(request):
    if request.method == 'POST':
        form = CategorieForm(request.POST)
        if form.is_valid():
            categorie = form.save()
            categorie.save()
            return render(request, 'ajouter_categorie.html', {'form': form, 'success': True})
    else:
        form = CategorieForm()
    return render(request, 'ajouter_categorie.html', {'form': form})