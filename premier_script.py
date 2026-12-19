"""Premier script du fil rouge.

Objectif : lire incidents.csv et répondre à trois questions :
  1. Afficher les 3 premiers incidents : id, date, service.
  2. Compter les incidents par service.
  3. Compter les incidents par statut.

À écrire chaque fois qu'un TODO est rencontré.
Lancer avec : python premier_script.py
"""

import csv

FICHIER = "incidents.csv"


def lire_incidents(chemin):
    """Retourne la liste des incidents (une ligne = un dictionnaire)."""
    with open(chemin, newline="", encoding="utf-8") as f:
        # TODO 1 : lire le fichier avec csv.DictReader
        # indices : lecteur = csv.DictReader(f) ; incidents = list(lecteur)
        pass


def afficher_trois_premiers(incidents):
    """Affiche id, date et service des trois premiers incidents."""
    # TODO 2 : parcourir les trois premiers et afficher avec une f-string
    # attendu : "INC-001 | 2026-11-03 | auth-mfa"
    pass


def compter_par(incidents, cle):
    """Compte les occurrences de chaque valeur d'une clé."""
    comptes = {}
    # TODO 3 : parcourir la liste et incrémenter comptes[valeur]
    # indice : comptes[valeur] = comptes.get(valeur, 0) + 1
    return comptes


def afficher_comptes(titre, comptes):
    print(f"\n{titre}")
    # TODO 4 : parcourir comptes.items() et afficher "clé : valeur"
    pass


def main():
    incidents = lire_incidents(FICHIER)
    if incidents is None:
        print("Le fichier n'a pas pu être lu.")
        return
    afficher_trois_premiers(incidents)
    afficher_comptes("Incidents par service", compter_par(incidents, "service"))
    afficher_comptes("Incidents par statut", compter_par(incidents, "statut"))


if __name__ == "__main__":
    main()
