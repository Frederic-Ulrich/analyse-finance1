# Analyse financiere d'un centre commercial (projet de cours)
# J'utilise juste csv et matplotlib, pas encore vu pandas en cours

import csv
import matplotlib.pyplot as plt

nom_fichier = "donnees_financieres.csv"

# ----- Lecture du fichier csv -----
lignes = []
with open(nom_fichier, "r", encoding="utf-8") as f:
    lecteur = csv.DictReader(f)
    for ligne in lecteur:
        lignes.append(ligne)

print("Nombre de transactions dans le fichier:", len(lignes))

# ----- Calcul des totaux (seulement les transactions "Paye") -----
total_revenus = 0
total_depenses = 0
nb_payees = 0
nb_en_attente = 0

for ligne in lignes:
    montant = float(ligne["montant_fcfa"])

    if ligne["statut"] == "Paye":
        nb_payees = nb_payees + 1
        if ligne["type"] == "Revenu":
            total_revenus = total_revenus + montant
        else:
            total_depenses = total_depenses + montant
    else:
        nb_en_attente = nb_en_attente + 1

resultat_net = total_revenus - total_depenses

if total_revenus != 0:
    marge_nette = (resultat_net / total_revenus) * 100
else:
    marge_nette = 0

print("")
print("Total revenus:", round(total_revenus, 2), "FCFA")
print("Total depenses:", round(total_depenses, 2), "FCFA")
print("Resultat net:", round(resultat_net, 2), "FCFA")
print("Marge nette:", round(marge_nette, 2), "%")
print("Transactions payees:", nb_payees)
print("Transactions en attente:", nb_en_attente)

# ----- Quelques statistiques simples sur les montants payes -----
montants = []
for ligne in lignes:
    if ligne["statut"] == "Paye":
        montants.append(float(ligne["montant_fcfa"]))

moyenne = sum(montants) / len(montants)
montant_min = min(montants)
montant_max = max(montants)

# calcul de la mediane a la main
montants_tries = sorted(montants)
n = len(montants_tries)
milieu = n // 2
if n % 2 == 0:
    mediane = (montants_tries[milieu - 1] + montants_tries[milieu]) / 2
else:
    mediane = montants_tries[milieu]

print("")
print("--- Statistiques sur les montants (transactions payees) ---")
print("Moyenne:", round(moyenne, 2))
print("Mediane:", round(mediane, 2))
print("Montant minimum:", montant_min)
print("Montant maximum:", montant_max)

# ----- Total des depenses par categorie -----
depenses_par_categorie = {}
for ligne in lignes:
    if ligne["type"] == "Depense" and ligne["statut"] == "Paye":
        cat = ligne["categorie"]
        montant = float(ligne["montant_fcfa"])
        if cat in depenses_par_categorie:
            depenses_par_categorie[cat] = depenses_par_categorie[cat] + montant
        else:
            depenses_par_categorie[cat] = montant

plus_grosse_categorie = max(depenses_par_categorie, key=depenses_par_categorie.get)
print("")
print("Categorie avec le plus de depenses:", plus_grosse_categorie)

# ----- Graphique 1: depenses par categorie -----
plt.figure(figsize=(10, 6))
noms_categories = list(depenses_par_categorie.keys())
valeurs_categories = list(depenses_par_categorie.values())
plt.barh(noms_categories, valeurs_categories)
plt.title("Depenses par categorie")
plt.xlabel("Montant (FCFA)")
plt.tight_layout()
plt.savefig("depenses_par_categorie.png")
plt.show()
plt.close()
print("Graphique enregistre: depenses_par_categorie.png")

# ----- Graphique 2: revenus et depenses par mois -----
revenus_par_mois = {}
depenses_par_mois = {}

for ligne in lignes:
    if ligne["statut"] != "Paye":
        continue
    mois = ligne["date"][0:7]  # exemple: "2025-03"
    montant = float(ligne["montant_fcfa"])
    if ligne["type"] == "Revenu":
        if mois in revenus_par_mois:
            revenus_par_mois[mois] = revenus_par_mois[mois] + montant
        else:
            revenus_par_mois[mois] = montant
    else:
        if mois in depenses_par_mois:
            depenses_par_mois[mois] = depenses_par_mois[mois] + montant
        else:
            depenses_par_mois[mois] = montant

mois_tries = sorted(revenus_par_mois.keys())
liste_revenus = []
liste_depenses = []
for m in mois_tries:
    liste_revenus.append(revenus_par_mois.get(m, 0))
    liste_depenses.append(depenses_par_mois.get(m, 0))

positions = range(len(mois_tries))
positions_decalees = [p + 0.4 for p in positions]

plt.figure(figsize=(11, 6))
plt.bar(positions, liste_revenus, width=0.4, label="Revenus")
plt.bar(positions_decalees, liste_depenses, width=0.4, label="Depenses")
plt.xticks([p + 0.2 for p in positions], mois_tries, rotation=45)
plt.title("Revenus et depenses par mois")
plt.ylabel("Montant (FCFA)")
plt.legend()
plt.tight_layout()
plt.savefig("revenus_vs_depenses.png")
plt.show()
plt.close()
print("Graphique enregistre: revenus_vs_depenses.png")

# ----- Ecriture d'un petit rapport texte -----
rapport = open("rapport.txt", "w", encoding="utf-8")
rapport.write("RAPPORT D'ANALYSE FINANCIERE\n")
rapport.write("============================\n\n")
rapport.write("Nombre de transactions: " + str(len(lignes)) + "\n")
rapport.write("Transactions payees: " + str(nb_payees) + "\n")
rapport.write("Transactions en attente: " + str(nb_en_attente) + "\n\n")
rapport.write("Total revenus: " + str(round(total_revenus, 2)) + " FCFA\n")
rapport.write("Total depenses: " + str(round(total_depenses, 2)) + " FCFA\n")
rapport.write("Resultat net: " + str(round(resultat_net, 2)) + " FCFA\n")
rapport.write("Marge nette: " + str(round(marge_nette, 2)) + " %\n\n")
rapport.write("Moyenne des montants: " + str(round(moyenne, 2)) + "\n")
rapport.write("Mediane des montants: " + str(round(mediane, 2)) + "\n")
rapport.write("Categorie la plus depensiere: " + plus_grosse_categorie + "\n")
rapport.close()

print("")
print("Rapport enregistre dans rapport.txt")
print("Fini !")
