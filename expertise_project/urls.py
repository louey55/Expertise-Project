"""
URL configuration for expertise_project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
"""
from django.contrib import admin
from django.urls import path
from django.contrib.auth.views import LogoutView
from rapports.views import dashboard, accueil, autre_page, saisie, SuperUserLoginView

urlpatterns = [
    path('admin/', admin.site.urls),             # Page d'administration
    path('', SuperUserLoginView.as_view(), name='login'),  # Page de login
    path('logout/', LogoutView.as_view(next_page='login'), name='logout'),  # Déconnexion avec redirection directe
    path('dashboard/', dashboard, name='dashboard'),  # Dashboard
    path('saisie/', saisie, name='saisie'),  # Nouvelle page de saisie
    path('accueil/', accueil, name='accueil'),        # Page d'accueil
    path('autre/', autre_page, name='autre_page'),    # Nouvelle page
]