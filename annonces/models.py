from django.db import models

# Create your models here.


class Categorie(models.Model):
    nom = models.CharField(max_length=100)

    def __str__(self):
        return self.nom

class Annonce(models.Model):
    titre = models.CharField(max_length=200)
    description = models.TextField()
    prix = models.IntegerField()
    statut = models.CharField(max_length=20, choices=[
        ('validée', 'Validée'),
        ('en attente', 'En Attente'),
        ('rejetée', 'Rejetée'),
    ], default='en attente')
    image = models.ImageField(upload_to='annonces_images/')
    categorie = models.ForeignKey(Categorie, on_delete=models.CASCADE)
    vendeur = models.ForeignKey('authentication.Utilisateurs', on_delete=models.CASCADE,blank=True, null=True)

    def __str__(self):
        return f"{self.titre} - {self.vendeur.username}"
