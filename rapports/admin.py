from django.contrib import admin
from .models import Societe, Employe, Rapport, Mission

admin.site.register(Societe)
admin.site.register(Employe)
admin.site.register(Rapport)
admin.site.register(Mission)