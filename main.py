type Vente = tuple[str, str, str, int, int]

def creer_ventes() -> list[Vente]:
    """Renvoie les ventes de la semaine."""
    return [
        ("lundi", "Oumarou", "riz", 5, 600),
        ("lundi", "Mariama", "sucre", 2, 850),
        ("mardi", "Oumarou", "huile", 1, 1500),
        ("mardi", "Farida", "riz", 10, 600),
        ("mercredi", "Mariama", "riz", 3, 600),
        ("mercredi", "Oumarou", "sucre", 4, 850),
        ("jeudi", "Hamza", "lait", 6, 500),
        ("jeudi", "Farida", "huile", 2, 1500),
        ("vendredi", "Oumarou", "lait", 2, 500),
        ("vendredi", "Mariama", "huile", 1, 1500),
    ]

def chiffre_par_article(ventes: list[Vente]) -> dict[str, int]:
    """Renvoie le montant total vendu pour chaque article."""
    resultat: dict[str, int] = {}
    for _, _, article, quantite, prix in ventes:
        resultat[article] = resultat.get(article, 0) + quantite * prix
    return resultat


def chiffre_par_client(ventes: list[Vente]) -> dict[str, int]:
    """Renvoie le montant total dépensé par chaque client."""
    resultat: dict[str, int] = {}
    for _, client, _, quantite, prix in ventes:
        resultat[client] = resultat.get(client, 0) + quantite * prix
    return resultat


def articles_par_client(ventes: list[Vente]) -> dict[str, list[str]]:
    """Renvoie, pour chaque client, la liste sans doublon et triée des articles achetés."""
    articles: dict[str, set[str]] = {}
    for _, client, article, _, _ in ventes:
        articles.setdefault(client, set()).add(article)
    return {client: sorted(noms) for client, noms in articles.items()}


def clients_du_jour(ventes: list[Vente], jour: str) -> set[str]:
    """Renvoie l'ensemble des clients venus ce jour-là."""
    return {client for j, client, _, _, _ in ventes if j == jour}


def clients_fideles(ventes: list[Vente], jours: list[str]) -> set[str]:
    """Renvoie les clients venus chacun des jours de la liste."""
    if not jours:
        return set()
    fideles = clients_du_jour(ventes, jours[0])
    for jour in jours[1:]:
        fideles = fideles & clients_du_jour(ventes, jour)
    return fideles


def ventes_superieures(ventes: list[Vente], seuil: int) -> list[Vente]:
    """Renvoie les ventes dont le montant dépasse le seuil (une compréhension)."""
    return [vente for vente in ventes if vente[3] * vente[4] > seuil]


def articles_vendus(ventes: list[Vente]) -> set[str]:
    """Renvoie l'ensemble des articles vendus (une compréhension)."""
    return {article for _, _, article, _, _ in ventes}


def prix_par_article(ventes: list[Vente]) -> dict[str, int]:
    """Renvoie le prix unitaire de chaque article (une compréhension)."""
    return {article: prix for _, _, article, _, prix in ventes}


def meilleur_client(ventes: list[Vente]) -> str:
    """Renvoie le nom du client qui a le plus dépensé."""
    chiffres = chiffre_par_client(ventes)
    return max(chiffres, key=chiffres.get)


def main() -> None:
    """Affiche les informations demandées par le TP."""
    ventes = creer_ventes()

    print("Chiffre d'affaires par article")
    chiffres = chiffre_par_article(ventes)
    for article, montant in sorted(chiffres.items(), key=lambda item: item[1], reverse=True):
        print(f"  {article:<10} : {montant} FCFA")

    print()
    meilleur = meilleur_client(ventes)
    montant_meilleur = chiffre_par_client(ventes)[meilleur]
    print(f"Meilleur client : {meilleur} ({montant_meilleur} FCFA)")

    print()
    print("Articles achetés par client")
    for client, articles in articles_par_client(ventes).items():
        print(f"  {client} : {', '.join(articles)}")

    print()
    fideles = clients_fideles(ventes, ["lundi", "mardi", "mercredi"])
    print(f"Clients venus lundi, mardi et mercredi : {', '.join(sorted(fideles))}")


if __name__ == "__main__":
    main()
