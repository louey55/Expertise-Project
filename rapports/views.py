from django.shortcuts import render, redirect
from django.contrib.auth.views import LoginView
from django.contrib.auth.decorators import login_required
from .models import Rapport, Societe, Employe, Mission
from django.db.models import Sum
from datetime import datetime

class SuperUserLoginView(LoginView):
    template_name = 'login.html'

    def form_valid(self, form):
        user = form.get_user()
        if not user.is_superuser:
            return self.form_invalid(form)
        return super().form_valid(form)

@login_required
def accueil(request):
    return render(request, 'accueil.html')

@login_required
def autre_page(request):
    return render(request, 'autre_page.html')

@login_required
def dashboard(request):
    mois = int(request.GET.get('mois', 12))
    annee = int(request.GET.get('annee', 2025))

    rapport, created = Rapport.objects.get_or_create(mois=mois, annee=annee)
    societes = Societe.objects.filter(mission__rapport=rapport).distinct()
    employes = Employe.objects.filter(missions__rapport=rapport).distinct()

    if request.method == "POST":
        action = request.POST.get("action")
        if action == "delete_societe":
            soc_id = int(request.POST.get('societe_delete'))
            Societe.objects.filter(id=soc_id).delete()

        elif action == "delete_employe":
            emp_id = int(request.POST.get('employe_delete'))
            Employe.objects.filter(id=emp_id).delete()

        elif action == "add_societe":
            nom = request.POST.get("societe_nom")
            if nom:
                Societe.objects.create(nom=nom)
            return redirect(f'/dashboard/?mois={mois}&annee={annee}')

        elif action == "add_employe":
            nom = request.POST.get("employe_nom")
            if nom:
                Employe.objects.create(nom=nom)
            return redirect(f'/dashboard/?mois={mois}&annee={annee}')

        return redirect(f'/dashboard/?mois={mois}&annee={annee}')

    # Tableau de données
    data = []
    for soc in societes:
        row = {'societe': soc.nom}
        total_ligne = 0
        for emp in employes:
            missions = Mission.objects.filter(rapport=rapport, societe=soc, team=emp)
            valeur = missions.count()
            row[emp.nom] = valeur
            total_ligne += valeur
        row['nb_expertise'] = total_ligne // 2
        row['total_quantite'] = Mission.objects.filter(rapport=rapport, societe=soc).aggregate(Sum('quantite'))['quantite__sum'] or 0
        data.append(row)

    totals = {}
    for emp in employes:
        total = Mission.objects.filter(rapport=rapport, team=emp).count()
        totals[emp.nom] = total

    total_general = sum(totals.values()) // 2
    total_quantite_general = Mission.objects.filter(rapport=rapport).aggregate(Sum('quantite'))['quantite__sum'] or 0

    # Graphiques
    employe_names = [emp.nom for emp in employes]
    employe_values = [totals.get(emp.nom, 0) for emp in employes]
    societe_names = [row['societe'] for row in data]
    societe_expertise = [row['nb_expertise'] for row in data]
    societe_quantite = [row['total_quantite'] for row in data]

    mois_labels = list(range(1, 13))
    societe_monthly = []
    employe_monthly = []
    for m in mois_labels:
        rapport_m = Rapport.objects.filter(mois=m, annee=annee).first()
        if rapport_m:
            num_missions = Mission.objects.filter(rapport=rapport_m).count()
        else:
            num_missions = 0
        societe_monthly.append(num_missions)
        employe_monthly.append(num_missions)

    return render(request, 'dashboard.html', {
        'data': data,
        'employes': employes,
        'totals': totals,
        'total_general': total_general,
        'total_quantite_general': total_quantite_general,
        'mois': mois,
        'annee': annee,
        'societes': societes,
        'employe_names': employe_names,
        'employe_values': employe_values,
        'societe_names': societe_names,
        'societe_expertise': societe_expertise,
        'societe_quantite': societe_quantite,
        'mois_labels': mois_labels,
        'societe_monthly': societe_monthly,
        'employe_monthly': employe_monthly
    })

@login_required
def saisie(request):
    if request.method == "POST":
        date_str = request.POST.get('date')
        d = datetime.strptime(date_str, '%Y-%m-%d').date()
        mois = d.month
        annee = d.year
        rapport, _ = Rapport.objects.get_or_create(mois=mois, annee=annee)
        societe_nom = request.POST.get('societe_nom')
        employe1_nom = request.POST.get('employe1_nom')
        employe2_nom = request.POST.get('employe2_nom')
        produit = request.POST.get('produit')
        quantite = int(request.POST.get('quantite', 0))

        societe, _ = Societe.objects.get_or_create(nom=societe_nom)
        employe1, _ = Employe.objects.get_or_create(nom=employe1_nom)
        employe2, _ = Employe.objects.get_or_create(nom=employe2_nom)

        # Vérifier si une mission existe déjà pour cette société et ce produit
        mission_existante = Mission.objects.filter(societe_id=societe.id, produit=produit, rapport__annee=annee).first()
        if mission_existante:
            # Additionner la quantité
            mission_existante.quantite += quantite
            mission_existante.save()
        else:
            # Créer une nouvelle mission
            mission = Mission.objects.create(rapport=rapport, date=d, societe=societe, produit=produit, quantite=quantite)
            mission.team.set([employe1, employe2])

        return redirect('saisie')

    # Affichage des missions
    all_missions = Mission.objects.all().order_by('-date')
    missions = []
    for m in all_missions:
        team_names = ', '.join([e.nom for e in m.team.all()])
        missions.append({'date': m.date, 'team_names': team_names, 'societe': m.societe.nom, 'produit': m.produit, 'quantite': m.quantite})

    # Rapport annuel pour 2025
    annee = 2025
    data = Mission.objects.filter(rapport__annee=annee).values('societe__nom', 'produit').annotate(total_quantite=Sum('quantite')).order_by('societe__nom', 'produit')
    total_quantite_general = Mission.objects.filter(rapport__annee=annee).aggregate(Sum('quantite'))['quantite__sum'] or 0

    return render(request, 'saisie.html', {
        'missions': missions,
        'annee': annee,
        'data': data,
        'total_quantite_general': total_quantite_general,
    })