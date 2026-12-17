
import csv
import os
import matplotlib.pyplot as plt

DOSSIER = os.path.dirname(os.path.abspath(__file__))

table_2008 = []
with open(os.path.join(DOSSIER, 'donnees_2008.csv'), newline='') as fichier:
    for ligne in csv.reader(fichier, delimiter=','):
        table_2008.append(ligne)

table_2016 = []
with open(os.path.join(DOSSIER, 'donnees_2016.csv'), newline='') as fichier:
    for ligne in csv.reader(fichier, delimiter=','):
        table_2016.append(ligne)

table_2021 = []
with open(os.path.join(DOSSIER, 'donnees_2021.csv'), newline='') as fichier:
    for ligne in csv.reader(fichier, delimiter=';'):
        table_2021.append(ligne)

table_2023 = []
with open(os.path.join(DOSSIER, 'donnees_2023.csv'), newline='') as fichier:
    for ligne in csv.reader(fichier, delimiter=';'):
        table_2023.append(ligne)


communes_yonne = []

for ligne in table_2023:
    if ligne[2] == "89":
        communes_yonne.append(ligne)


grandes_communes = []

for k in range(10):
    plus_grande = communes_yonne[0]

    for commune in communes_yonne:
        if int(commune[10]) > int(plus_grande[10]):
            plus_grande = commune

    grandes_communes.append(plus_grande)
    communes_yonne.remove(plus_grande)


print("Commune ; 2008 ; 2016 ; 2021 ; 2023")

for commune in grandes_communes:
    numero = commune[6]
    nom = commune[7]
    pop_2023 = commune[10]

    pop_2008 = "?"
    for ligne in table_2008:
        if ligne[2] + ligne[5] == numero:
            pop_2008 = ligne[9]

    pop_2016 = "?"
    for ligne in table_2016:
        if ligne[2] + ligne[5] == numero:
            pop_2016 = ligne[9]

    pop_2021 = "?"
    for ligne in table_2021:
        if ligne[2] == numero:
            pop_2021 = ligne[5]

    print(nom, ";", pop_2008, ";", pop_2016, ";", pop_2021, ";", pop_2023)


print()
print("Évolution des 10 plus grandes communes entre 2008 et 2023")

evolutions = []

for commune in grandes_communes:
    numero = commune[6]
    nom = commune[7]
    pop_2023 = int(commune[10])

    pop_2008 = 0

    for ligne in table_2008:
        if ligne[2] + ligne[5] == numero:
            pop_2008 = int(ligne[9])

    if pop_2008 == 0:
        print(nom, ": pas de donnée en 2008")
    else:
        evolution = (pop_2023 - pop_2008) / pop_2008 * 100
        evolutions.append([nom, evolution])
        print(nom, ":", pop_2008, "->", pop_2023,
              "soit", round(evolution, 1), "%")


evolutions.sort(key=lambda x: x[1])

print()
print("Classement des communes de la plus forte baisse à la plus forte hausse")

for commune in evolutions:
    print(commune[0], ":", round(commune[1], 1), "%")


def population_commune(numero):
    pop_2008 = 0
    for ligne in table_2008:
        if ligne[2] + ligne[5] == numero:
            pop_2008 = int(ligne[9])

    pop_2016 = 0
    for ligne in table_2016:
        if ligne[2] + ligne[5] == numero:
            pop_2016 = int(ligne[9])

    pop_2021 = 0
    for ligne in table_2021:
        if ligne[2] == numero:
            pop_2021 = int(ligne[5])

    pop_2023 = 0
    for ligne in table_2023:
        if ligne[6] == numero:
            pop_2023 = int(ligne[10])

    return [pop_2008, pop_2016, pop_2021, pop_2023]


pop_auxerre = population_commune("89024")


print()
print("Population d'Auxerre")

print("2008 :", pop_auxerre[0])
print("2016 :", pop_auxerre[1])
print("2021 :", pop_auxerre[2])
print("2023 :", pop_auxerre[3])


dep_2008 = 0
for ligne in table_2008:
    if ligne[2] == "89":
        dep_2008 = dep_2008 + int(ligne[7])

dep_2016 = 0
for ligne in table_2016:
    if ligne[2] == "89":
        dep_2016 = dep_2016 + int(ligne[7])

dep_2021 = 0
for ligne in table_2021:
    if ligne[1] == "89":
        dep_2021 = dep_2021 + int(ligne[3])

dep_2023 = 0
for ligne in table_2023:
    if ligne[2] == "89":
        dep_2023 = dep_2023 + int(ligne[8])



pop_aglo_total = [0, 0, 0, 0]

for commune in grandes_communes:
    numero = commune[6]
    populations = population_commune(numero)

    for i in range(4):
        pop_aglo_total[i] += populations[i]


print()
print("Population de l'agglomération totale (10 plus grandes communes)")

print("2008 :", pop_aglo_total[0])
print("2016 :", pop_aglo_total[1])
print("2021 :", pop_aglo_total[2])
print("2023 :", pop_aglo_total[3])



print()
print("Population de l'Yonne")

print("2008 :", dep_2008)
print("2016 :", dep_2016)
print("2021 :", dep_2021)
print("2023 :", dep_2023)

evolution = (dep_2023 - dep_2008) / dep_2008 * 100

print("Évolution 2008 -> 2023 :", round(evolution, 1), "%")


noms = []
valeurs = []

for commune in evolutions:
    noms.append(commune[0])
    valeurs.append(commune[1])

plt.figure(figsize=(12, 6))

plt.bar(noms, valeurs)

plt.title("Évolution de la population des 10 plus grandes communes (2008-2023)")
plt.ylabel("Évolution de la population (%)")
plt.axhline(0)
plt.xticks(rotation=45)
plt.tight_layout()

plt.show()


zones = ["Yonne", "Auxerre", "Agglomération totale"]

evolutions_zones = [
    (dep_2023 - dep_2008) / dep_2008 * 100,
    (pop_auxerre[3] - pop_auxerre[0]) / pop_auxerre[0] * 100,
    (pop_aglo_total[3] - pop_aglo_total[0]) / pop_aglo_total[0] * 100
]

plt.figure(figsize=(9, 6))

plt.bar(zones, evolutions_zones)

plt.title("Évolution de la population entre 2008 et 2023")
plt.ylabel("Évolution de la population (%)")
plt.axhline(0)

plt.tight_layout()
plt.show()