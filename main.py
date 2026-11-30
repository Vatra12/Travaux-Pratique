type Article = tuple[str, int, int]


def creer_stock_initial() -> list[Article]:
    """Renvoie une liste d'au moins six articles, dont deux en quantité < 5."""
    return [
        ("Riz 25 kg", 12500, 12),
        ("Sucre 1 kg", 850, 3),
        ("Huile 1 L", 1500, 20),
        ("Lait en poudre", 2500, 4),
        ("Savon", 400, 50),
        ("Thé vert", 1200, 8),
    ]


def afficher_stock(stock: list[Article]) -> None:
    """Affiche le stock en colonnes alignées."""
    print(f"{'N°':<4}{'Nom':<20}{'Prix':>10}{'Qté':>6}{'Valeur':>12}")
    print("-" * 52)
    for numero, (nom, prix, quantite) in enumerate(stock, start=1):
        valeur = prix * quantite
        print(f"{numero:<4}{nom:<20}{prix:>10}{quantite:>6}{valeur:>12}")


def valeur_totale(stock: list[Article]) -> int:
    """Renvoie la valeur totale du stock."""
    total = 0
    for _, prix, quantite in stock:
        total += prix * quantite
    return total


def articles_a_commander(stock: list[Article], seuil: int) -> list[str]:
    """Renvoie les noms des articles dont la quantité est inférieure au seuil."""
    return [nom for nom, _, quantite in stock if quantite < seuil]


def trier_par_valeur(stock: list[Article]) -> list[Article]:
    """Renvoie une nouvelle liste triée de la plus grande valeur à la plus petite."""
    return sorted(stock, key=lambda article: article[1] * article[2], reverse=True)


def chercher(stock: list[Article], nom: str) -> int | None:
    """Renvoie la position de l'article portant ce nom (sans tenir compte des majuscules), ou None."""
    for position, (nom_article, _, _) in enumerate(stock):
        if nom_article.lower() == nom.lower():
            return position
    return None


def ajouter_article(stock: list[Article], article: Article) -> None:
    """Ajoute un article au stock, sauf si un article du même nom existe déjà."""
    if chercher(stock, article[0]) is None:
        stock.append(article)
    else:
        print(f"L'article {article[0]} existe déjà.")


def vendre(stock: list[Article], nom: str, quantite: int) -> bool:
    """Diminue la quantité de l'article. Modifie le stock en place.

    Renvoie True si la vente est possible, False si l'article est inconnu
    ou si la quantité est insuffisante.
    """
    position = chercher(stock, nom)
    if position is None:
        return False
    nom_article, prix, quantite_stock = stock[position]
    if quantite > quantite_stock:
        return False
    stock[position] = (nom_article, prix, quantite_stock - quantite)
    return True


def main() -> None:
    """Affiche le menu et exécute les choix de l'utilisateur."""
    stock = creer_stock_initial()

    while True:
        print()
        print("1. Afficher le stock")
        print("2. Afficher le stock trié par valeur")
        print("3. Lister les articles à commander")
        print("4. Enregistrer une vente")
        print("5. Ajouter un article")
        print("0. Quitter")
        choix = input("Votre choix : ").strip()

        match choix:
            case "1":
                afficher_stock(stock)
            case "2":
                afficher_stock(trier_par_valeur(stock))
            case "3":
                for nom in articles_a_commander(stock, 5):
                    print(f"- {nom}")
            case "4":
                nom = input("Nom de l'article : ").strip()
                quantite = int(input("Quantité vendue : "))
                if vendre(stock, nom, quantite):
                    print("Vente enregistrée.")
                else:
                    print("Vente impossible : article inconnu ou stock insuffisant.")
            case "5":
                nom = input("Nom du nouvel article : ").strip()
                prix = int(input("Prix unitaire : "))
                quantite = int(input("Quantité : "))
                ajouter_article(stock, (nom, prix, quantite))
            case "0":
                print("Fin du programme.")
                break
            case _:
                print("Choix invalide.")


if __name__ == "__main__":
    main()
