"""
URL configuration for expertise_project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from rapports.views import dashboard, accueil, autre_page

urlpatterns = [
    path('admin/', admin.site.urls),             # Page d'administration
    path('dashboard/', dashboard, name='dashboard'),  # Dashboard
    path('accueil/', accueil, name='accueil'),        # Page d'accueil
    path('autre/', autre_page, name='autre_page'),    # Nouvelle page
]
