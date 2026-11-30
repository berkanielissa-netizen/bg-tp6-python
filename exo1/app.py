students = [
    (1000, "JOHN", "DOE", 14, 5),
    (2000, "BOB", "CARLTON", 7, 1),
    (3000, "RAYANE", "SMITH", 13, 3),
]
#definition des fonctions A, B et C
#fonction B prend comme parametre une note et retourne un boolean
def B(note: float) -> bool:
    return note >= 10
#fonction A prend comme parametre une liste d'etudiant et retourne une liste de dictionnaires
def A(students: list) -> list:
    result = []  # on crée une liste vide (slide 26)
    # on fait une boucle for (slide 38) sur la liste des étudiants
    for s in students:
        mat = s[0] 
        note = float(s[3])  # la note est le 4e élément du tuple
        # Condition if / else (slide 35) 
        # appel de B pour décider du résultat
        if B(note):
            statut = "ADMIS"
        else:
            statut = "AJOURNE"
            
        result.append({"mat": mat, "result": statut}) #ajouté à la fin de la liste avec append (slide 27)
    return result

#fonction C prend comme parametre une liste d'etudiants et retoune le resultat de chaque etudiant
def C(students: list) -> None:
    resultats = A(students)  # liste de dictionnaires (slide 32)
    # Boucle for (slide 38)
    for r in resultats:
        # Accès à une valeur de dictionnaire par sa clé (slide 31) et on utilisef-string pour formater (slide 55)
        print(f"{r['mat']}: {r['result']}")


# Point d'entrée du programme (slide 55)
if __name__ == "__main__":
    C(students)