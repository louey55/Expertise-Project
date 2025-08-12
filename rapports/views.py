from django.shortcuts import render, redirect
from .models import Rapport, Societe, Employe, Expertise
from django.db.models import Sum

def accueil(request):
    return render(request, 'accueil.html')

def autre_page(request):
    return render(request, 'autre_page.html')

def dashboard(request):
    mois = int(request.GET.get('mois', 12))
    annee = int(request.GET.get('annee', 2025))

    rapport, created = Rapport.objects.get_or_create(mois=mois, annee=annee)
    societes = Societe.objects.filter(rapport=rapport)
    employes = Employe.objects.filter(rapport=rapport)

    if request.method == "POST":
        action = request.POST.get("action")
        if action == "add_expertise":
            soc_id = int(request.POST.get('societe'))
            emp_id = int(request.POST.get('employe'))
            valeur = int(request.POST.get('valeur', 0))
            societe = Societe.objects.get(id=soc_id)
            employe = Employe.objects.get(id=emp_id)
            Expertise.objects.create(rapport=rapport, societe=societe, employe=employe, valeur=valeur)
            return redirect(f'/dashboard/?mois={mois}&annee={annee}')

        elif action == "delete_societe":
            soc_id = int(request.POST.get('societe_delete'))
            Societe.objects.filter(id=soc_id, rapport=rapport).delete()

        elif action == "delete_employe":
            emp_id = int(request.POST.get('employe_delete'))
            Employe.objects.filter(id=emp_id, rapport=rapport).delete()

        elif action == "add_societe":
            nom = request.POST.get("societe_nom")
            if nom:
                Societe.objects.create(nom=nom, rapport=rapport)
            return redirect(f'/dashboard/?mois={mois}&annee={annee}')

        elif action == "add_employe":
            nom = request.POST.get("employe_nom")
            if nom:
                Employe.objects.create(nom=nom, rapport=rapport)
            return redirect(f'/dashboard/?mois={mois}&annee={annee}')

        return redirect(f'/dashboard/?mois={mois}&annee={annee}')

    # Tableau de données
    data = []
    for soc in societes:
        row = {'societe': soc.nom}
        total_ligne = 0
        for emp in employes:
            valeur = Expertise.objects.filter(
                rapport=rapport, societe=soc, employe=emp
            ).aggregate(Sum('valeur'))['valeur__sum'] or 0
            row[emp.nom] = valeur
            total_ligne += valeur
        row['nb_expertise'] = total_ligne // 2
        data.append(row)

    totals = {}
    for emp in employes:
        total = Expertise.objects.filter(
            rapport=rapport, employe=emp
        ).aggregate(Sum('valeur'))['valeur__sum'] or 0
        totals[emp.nom] = total

    total_general = sum(totals.values()) // 2

    # Graphiques
    employe_names = [emp.nom for emp in employes]
    employe_values = [totals[emp.nom] for emp in employes]
    societe_names = [row['societe'] for row in data]
    societe_expertise = [row['nb_expertise'] for row in data]

    mois_labels = list(range(1, 13))
    societe_monthly = []
    employe_monthly = []
    for m in mois_labels:
        total_soc = Expertise.objects.filter(
            rapport__mois=m, rapport__annee=annee
        ).aggregate(Sum('valeur'))['valeur__sum'] or 0
        societe_monthly.append(total_soc)

        total_emp = Expertise.objects.filter(
            rapport__mois=m, rapport__annee=annee
        ).aggregate(Sum('valeur'))['valeur__sum'] or 0
        employe_monthly.append(total_emp)

    return render(request, 'dashboard.html', {
        'data': data,
        'employes': employes,
        'totals': totals,
        'total_general': total_general,
        'mois': mois,
        'annee': annee,
        'societes': societes,
        'employe_names': employe_names,
        'employe_values': employe_values,
        'societe_names': societe_names,
        'societe_expertise': societe_expertise,
        'mois_labels': mois_labels,
        'societe_monthly': societe_monthly,
        'employe_monthly': employe_monthly
    })
