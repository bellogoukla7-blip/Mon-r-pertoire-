# Fonction pour calculer la somme des diviseurs propres d'un nombre
def somme_diviseurs(n):
    """
    Renvoie la somme des diviseurs propres de n (exclut n lui-même)
    """
    return sum(i for i in range(1, n) if n % i == 0)

# Fonction pour trouver les paires de nombres amicaux dans une plage donnée
def nombres_amicaux(limite):
    """
    Cette fonction affiche toutes les paires de nombres amicaux
    inférieurs ou égaux à 'limite'
    """
    amicaux = []
    for a in range(2, limite+1):
        b = somme_diviseurs(a)
        if b > a and somme_diviseurs(b) == a:
            amicaux.append((a, b))
    return amicaux

# Exemple d'utilisation
if __name__ == "__main__":
    limite = int(input("Entrez la limite supérieure pour chercher des nombres amicaux : "))
    resultats = nombres_amicaux(limite)
    if resultats:
        print("Paires de nombres amicaux trouvées :", resultats)
    else:
        print("Aucune paire de nombres amicaux trouvée.")
