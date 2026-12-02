taches = []


def ajouter_tache():
    titre = input("Titre de la tâche : ").strip()
    if titre == "":
        print("Erreur : le titre ne peut pas être vide.")
    else:
        taches.append({"titre": titre, "terminee": False})
        print("Tâche ajoutée avec succès.")


def etat(tache):
    if tache["terminee"]:
        return "Terminée"
    return "À faire"


def afficher_taches():
    if len(taches) == 0:
        print("Aucune tâche pour le moment.")
    else:
        print("--- Liste des tâches ---")
        for i in range(len(taches)):
            print(f"{i + 1}. [{etat(taches[i])}] {taches[i]['titre']}")


def rechercher_tache():
    mot = input("Mot-clé à rechercher : ").strip().lower()
    trouve = False
    for i in range(len(taches)):
        if mot in taches[i]["titre"].lower():
            print(f"{i + 1}. [{etat(taches[i])}] {taches[i]['titre']}")
            trouve = True
    if not trouve:
        print("Aucune tâche ne correspond à ce mot-clé.")


def choisir_numero():
    """Demande un numéro de tâche. Renvoie l'indice, ou -1 si invalide."""
    if len(taches) == 0:
        print("Aucune tâche pour le moment.")
        return -1
    afficher_taches()
    saisie = input("Numéro de la tâche : ").strip()
    if not saisie.isdigit() or int(saisie) < 1 or int(saisie) > len(taches):
        print(f"Numéro invalide. Choisissez un numéro entre 1 et {len(taches)}.")
        return -1
    return int(saisie) - 1


def modifier_tache():
    i = choisir_numero()
    if i == -1:
        return
    titre = input("Nouveau titre : ").strip()
    if titre == "":
        print("Erreur : le titre ne peut pas être vide.")
    else:
        taches[i]["titre"] = titre
        print("Tâche modifiée avec succès.")


def supprimer_tache():
    i = choisir_numero()
    if i == -1:
        return
    confirmation = input(f"Supprimer « {taches[i]['titre']} » ? (o/n) : ").strip().lower()
    if confirmation == "o":
        taches.pop(i)
        print("Tâche supprimée.")
    else:
        print("Suppression annulée.")


def terminer_tache():
    i = choisir_numero()
    if i == -1:
        return
    if taches[i]["terminee"]:
        print("Cette tâche est déjà terminée.")
    else:
        taches[i]["terminee"] = True
        print("Tâche marquée comme terminée.")


def afficher_menu():
    print()
    print("=== GESTION DES TÂCHES ===")
    print("1. Ajouter une tâche")
    print("2. Afficher")
    print("3. Rechercher")
    print("4. Modifier")
    print("5. Supprimer")
    print("6. Marquer comme terminée")
    print("0. Quitter")


choix = ""
while choix != "0":
    afficher_menu()
    choix = input("Votre choix : ").strip()
    if choix == "1":
        ajouter_tache()
    elif choix == "2":
        afficher_taches()
    elif choix == "3":
        rechercher_tache()
    elif choix == "4":
        modifier_tache()
    elif choix == "5":
        supprimer_tache()
    elif choix == "6":
        terminer_tache()
    elif choix == "0":
        print("Au revoir !")
    else:
        print("Option invalide.")
        # Auteurs : ahmed ben amara
