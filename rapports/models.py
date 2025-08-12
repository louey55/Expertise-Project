from django.db import models

class Rapport(models.Model):
    mois = models.IntegerField()
    annee = models.IntegerField()

    def __str__(self):
        return f"Rapport {self.mois}/{self.annee}"

class Societe(models.Model):
    rapport = models.ForeignKey(Rapport, on_delete=models.CASCADE, null=True, blank=True)

    nom = models.CharField(max_length=100)

    def __str__(self):
        return self.nom

class Employe(models.Model):
    rapport = models.ForeignKey(Rapport, on_delete=models.CASCADE, null=True, blank=True)

    nom = models.CharField(max_length=100)

    def __str__(self):
        return self.nom

class Expertise(models.Model):
    rapport = models.ForeignKey(Rapport, on_delete=models.CASCADE, null=True, blank=True)

    societe = models.ForeignKey(Societe, on_delete=models.CASCADE)
    employe = models.ForeignKey(Employe, on_delete=models.CASCADE)
    valeur = models.IntegerField(default=0)

