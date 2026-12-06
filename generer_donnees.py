# Ce programme genere des fausses transactions pour un centre commercial

import random
import csv
from datetime import date, timedelta

random.seed(42)  # pour avoir toujours les memes resultats quand je teste

# categories de revenus avec montant min et max (en FCFA)
categories_revenus = {
    "Loyer boutique": (900000, 2600000),
    "Parking": (25000, 220000),
    "Publicite": (150000, 900000),
    "Location salle evenement": (200000, 1200000),
    "Charges de service": (80000, 450000)
}

# categories de depenses avec montant min et max
categories_depenses = {
    "Salaires": (500000, 1800000),
    "Electricite": (250000, 1100000),
    "Eau": (40000, 220000),
    "Securite": (180000, 650000),
    "Nettoyage": (90000, 380000),
    "Entretien": (50000, 550000),
    "Assurance": (150000, 700000),
    "Marketing": (50000, 450000),
    "Administration": (40000, 300000),
    "Reparations": (80000, 950000)
}

methodes_paiement = ["Virement bancaire", "Mobile money", "Especes", "Cheque"]

date_debut = date(2025, 1, 1)
nb_jours_annee = 365

transactions = []

for i in range(2000):
    numero = i + 1

    # on tire au hasard si c'est un revenu ou une depense (43% de chance que ce soit un revenu)
    if random.random() < 0.43:
        type_transaction = "Revenu"
        categorie = random.choice(list(categories_revenus.keys()))
        montant_min, montant_max = categories_revenus[categorie]
    else:
        type_transaction = "Depense"
        categorie = random.choice(list(categories_depenses.keys()))
        montant_min, montant_max = categories_depenses[categorie]

    montant = random.randint(montant_min, montant_max)

    # on choisit une date au hasard dans l'annee 2025
    jour_random = random.randint(0, nb_jours_annee - 1)
    date_transaction = date_debut + timedelta(days=jour_random)

    # le statut est "Paye" la plupart du temps, "En attente" de temps en temps
    if random.random() < 0.94:
        statut = "Paye"
    else:
        statut = "En attente"

    transaction = {
        "id": "TXN" + str(numero).zfill(5),
        "date": date_transaction.strftime("%Y-%m-%d"),
        "type": type_transaction,
        "categorie": categorie,
        "montant_fcfa": montant,
        "methode_paiement": random.choice(methodes_paiement),
        "statut": statut
    }

    transactions.append(transaction)

# on trie la liste par date avant de l'enregistrer
transactions.sort(key=lambda t: t["date"])

# on ecrit tout dans un fichier csv
nom_colonnes = ["id", "date", "type", "categorie", "montant_fcfa", "methode_paiement", "statut"]

with open("donnees_financieres.csv", "w", newline="", encoding="utf-8") as fichier_csv:
    writer = csv.DictWriter(fichier_csv, fieldnames=nom_colonnes)
    writer.writeheader()
    for t in transactions:
        writer.writerow(t)

print("Fichier donnees_financieres.csv cree avec", len(transactions), "transactions.")
