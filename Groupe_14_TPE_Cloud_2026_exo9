# Fonction pour vérifier si une phrase est un palindrome
def est_palindrome(phrase):
    """
    Cette fonction vérifie si une phrase est un palindrome
    en ignorant les espaces, la ponctuation et la casse.
    """
    import string

    # Supprimer la ponctuation et convertir en minuscules
    phrase_nettoyee = ''.join(c.lower() for c in phrase if c.isalnum())

    # Vérifier si la chaîne nettoyée est égale à son inverse
    return phrase_nettoyee == phrase_nettoyee[::-1]

# Exemple d'utilisation
if __name__ == "__main__":
    phrase = input("Entrez une phrase : ")
    if est_palindrome(phrase):
        print("La phrase est un palindrome.")
    else:
        print("La phrase n'est pas un palindrome.")
