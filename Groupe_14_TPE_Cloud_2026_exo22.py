# Programme pour afficher un calendrier du mois
def afficher_calendrier(jours_dans_mois, premier_jour):
    """
    Affiche le calendrier du mois
    :param jours_dans_mois: nombre de jours dans le mois
    :param premier_jour: 1=lundi, ..., 7=dimanche
    """
    jours_semaine = ["LUN", "MAR", "MER", "JEU", "VEN", "SAM", "DIM"]
    
    # Affichage de l'en-tête
    print(" ".join(jours_semaine))
    
    # Espaces avant le premier jour
    print("    " * (premier_jour - 1), end="")

    # Affichage des jours
    for jour in range(1, jours_dans_mois + 1):
        print(f"{jour:>3}", end=" ")
        if (jour + premier_jour - 1) % 7 == 0:
            print()  # retour à la ligne après chaque semaine
    print()  # saut de ligne final

# Exemple d'utilisation
if __name__ == "__main__":
    jours_dans_mois = int(input("Entrez le nombre de jours dans le mois : "))
    premier_jour = int(input("Entrez le premier jour du mois (1=lundi, 7=dimanche) : "))
    afficher_calendrier(jours_dans_mois, premier_jour)
