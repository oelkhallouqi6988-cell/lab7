def presentation(nom, age):
    print(f"Je m'appelle {nom} et j'ai {age} ans.")


def additionner(a, b):
    total = a + b
    print(total)

def afficher_message(message, prefix="[INFO]"):
    print(f"{prefix} {message}")

def produit(*args):
    resultat = 1
    for valeur in args:
        resultat *= valeur
    return resultat

compteur = 0

def incrementer(valeur):
    return valeur + 1

compteur = incrementer(compteur)

def moyenne(notes):
    """Calcule la moyenne d'une liste de notes (retourne 0 si la liste est vide)."""
    if not notes:
        return 0
    return sum(notes) / len(notes)


def appliquer_bonus(notes, bonus=1):
    """Renvoie une nouvelle liste avec un bonus, chaque note étant limitée à 20."""
    return [min(note + bonus, 20) for note in notes]


def filtrer_notes(notes, seuil):
    """Renvoie une liste contenant uniquement les notes >= seuil."""
    return [note for note in notes if note >= seuil]


def rapport(notes, bonus=1, seuil=12, titre="Rapport des notes"):
    """Génère un rapport textuel regroupant les informations principales."""
    
    notes_bonus = appliquer_bonus(notes, bonus)
    notes_valides = filtrer_notes(notes, seuil)

    lignes = [
        f"=== {titre} ===",
        f"Notes originales : {notes}",
        f"Notes bonus (+{bonus}) : {notes_bonus}",
        f"Moyenne initiale : {moyenne(notes):.2f}",
        f"Moyenne avec bonus : {moyenne(notes_bonus):.2f}",
        f"Notes ≥ {seuil} : {notes_valides} (total : {len(notes_valides)})"
    ]

    return "\n".join(lignes)


    if   name == "_main_":
      notes = [12, 9, 15, 8, 17, 13, 19, 10]

    print(rapport(notes))
    print()
    print(rapport(notes, bonus=2, seuil=14, titre="Rapport avancé"))
  
def somme(*args):
    return sum(args)
def moyenne(notes):
    """Retourne la moyenne d'une liste, ou 0 si liste vide."""
    if not notes:
        return 0
    return sum(notes) / len(notes)

def sauvegarder_rapport(texte, fichier="rapport.txt"):
    with open(fichier, "w", encoding="utf-8") as f:
        f.write(texte)
   