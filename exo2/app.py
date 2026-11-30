#chaque compte est un dictionnaire (slide 31) et C est une liste de dictionnaires (slide 32)
C = [
    {"nom": "compte1", "solde": 3000},
    {"nom": "compte2", "solde": 500},
    {"nom": "compte3", "solde": 1500},
]

#fonction auxiliaire qui verifie que le montant est un nombre positif
#isinstance n'est pas vu en cours mais ca permet de verifier le type
def montant_valide(somme) -> bool:
    return isinstance(somme, (int, float)) and not isinstance(somme, bool) and somme > 0

#fonction deposer prend comme parametre un compte et une somme et retourne le compte modifie (dictionnaire)
def deposer(c: dict, somme: float) -> dict:
    # si le montant n'est pas valide on retourne une erreur (slide 35)
    if not montant_valide(somme):
        return {"erreur": "montant invalide", "compte": c["nom"], "solde": c["solde"]}
    # le dictionnaire est passe par reference donc il est modifie directement (slide 40)
    c["solde"] += somme
    return {"compte": c["nom"], "solde": c["solde"]}

#fonction retirer prend comme parametre un compte et une somme et retourne le compte modifie
def retirer(c: dict, somme: float) -> dict:
    # on refuse si le montant est invalide ou si le solde est insuffisant (slide 34 pour le or)
    if not montant_valide(somme) or somme > c["solde"]:
        return {"erreur": "montant invalide ou solde insuffisant", "compte": c["nom"], "solde": c["solde"]}
    c["solde"] -= somme
    return {"compte": c["nom"], "solde": c["solde"]}

#fonction afficher prend comme parametre la liste des comptes et affiche le solde total
def afficher(c: list) -> dict:
    total = 0
    # on parcourt la liste avec une boucle for (slide 38)
    for compte in c:
        total += compte["solde"]  # on recupere le solde avec sa cle (slide 31)
    print(f"Solde total : {total}")  # f-string (slide 55)
    return {"total": total}

#fonction filtre1000 retourne les comptes qui ont un solde >= 1000
#on utilise une list comprehension avec condition (slide 39)
def filtre1000(c: list) -> list:
    return [{"compte": x["nom"], "solde": x["solde"]} for x in c if x["solde"] >= 1000]

#fonction trier retourne les comptes tries par solde decroissant
#sorted avec key=lambda (slide 42), reverse=True pour l'ordre decroissant
def trier(c: list) -> list:
    tries = sorted(c, key=lambda x: x["solde"], reverse=True)
    return [{"compte": x["nom"], "solde": x["solde"]} for x in tries]


# Point d'entrée du programme (slide 55)
if __name__ == "__main__":
    print(deposer(C[0], 500))
    print(retirer(C[1], 200))
    print(retirer(C[1], 10000))  # refuse : solde insuffisant
    print(deposer(C[2], -5))     # refuse : montant invalide
    print(afficher(C))
    print(filtre1000(C))
    print(trier(C))