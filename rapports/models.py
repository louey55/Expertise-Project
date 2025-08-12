from django.db import models

class Rapport(models.Model):
    mois = models.IntegerField()
    annee = models.IntegerField()

    def __str__(self):
        return f"Rapport {self.mois}/{self.annee}"

class Societe(models.Model):
    nom = models.CharField(max_length=100)

    def __str__(self):
        return self.nom

class Employe(models.Model):
    nom = models.CharField(max_length=100)

    def __str__(self):
        return self.nom

class Mission(models.Model):
    rapport = models.ForeignKey(Rapport, on_delete=models.CASCADE, null=True, blank=True)
    date = models.DateField()
    societe = models.ForeignKey(Societe, on_delete=models.CASCADE)
    produit = models.CharField(max_length=100)
    quantite = models.IntegerField(default=0)
    team = models.ManyToManyField(Employe, related_name='missions')

    def __str__(self):
        return f"Mission {self.date} - {self.societe}"