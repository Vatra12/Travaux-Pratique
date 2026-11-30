"""TP 04 - Caisse multi-articles organisée en fonctions."""

NOM_BOUTIQUE = "ALIMENTATION AL BARAKA"
SEUIL_REMISE_10 = 50_000
SEUIL_REMISE_5 = 20_000
TAUX_REMISE_10 = 0.10
TAUX_REMISE_5 = 0.05
TAUX_FRAIS_MOBILE = 0.01
LARGEUR = 36


def calculer_taux_remise(montant: int) -> float:
    """Renvoie le taux de remise (0.10, 0.05 ou 0) selon le montant."""
    if montant >= SEUIL_REMISE_10:
        return TAUX_REMISE_10
    if montant >= SEUIL_REMISE_5:
        return TAUX_REMISE_5
    return 0.0


def calculer_remise(montant: int) -> int:
    """Renvoie la remise en francs."""
    return int(montant * calculer_taux_remise(montant))


def calculer_frais(net: int, mode: str) -> int:
    """Renvoie les frais selon le mode de paiement (E, M ou C)."""
    if mode == "M":
        return int(net * TAUX_FRAIS_MOBILE)
    return 0


def formater_montant(montant: int) -> str:
    """Renvoie le montant avec une espace entre les milliers, suivi de FCFA."""
    return f"{montant:,}".replace(",", " ") + " FCFA"


def saisir_entier_positif(message: str) -> int:
    """Redemande un entier strictement positif."""
    while True:
        valeur = int(input(message))
        if valeur > 0:
            return valeur
        print("La valeur doit être strictement positive.")


def saisir_mode_paiement() -> str:
    """Renvoie le mode de paiement : E, M ou C."""
    mode = input("Mode de paiement (E/M/C) : ").strip().upper()
    while mode not in ("E", "M", "C"):
        mode = input("Choix invalide. Mode de paiement (E/M/C) : ").strip().upper()
    return mode


def afficher_ligne(article: str, quantite: int, prix_unitaire: int) -> None:
    """Affiche une ligne alignée du ticket."""
    montant = quantite * prix_unitaire
    print(f"{article.upper():<18}{quantite:>4}{prix_unitaire:>10}{montant:>12}")


def afficher_recapitulatif(
    nombre_articles: int,
    montant_brut: int,
    remise: int,
    frais: int,
    net: int,
) -> None:
    """Affiche le bas du ticket."""
    print("-" * LARGEUR)
    print(f"Nombre d'articles : {nombre_articles}")
    print(f"Montant brut      : {formater_montant(montant_brut)}")
    print(f"Remise            : {formater_montant(remise)}")
    print(f"Frais             : {formater_montant(frais)}")
    print(f"Net à payer       : {formater_montant(net)}")


def main() -> None:
    """Enchaîne la saisie des articles, les calculs et l'affichage."""
    print("=" * LARGEUR)
    print(NOM_BOUTIQUE.center(LARGEUR))
    print("=" * LARGEUR)

    nombre_articles = 0
    montant_brut = 0

    while True:
        nom = input("Nom de l'article (vide pour terminer) : ").strip()
        if nom == "":
            break
        prix = saisir_entier_positif("Prix unitaire (FCFA) : ")
        quantite = saisir_entier_positif("Quantité : ")
        afficher_ligne(nom, quantite, prix)
        nombre_articles += 1
        montant_brut += prix * quantite

    if nombre_articles == 0:
        print("Aucun article saisi : pas de récapitulatif.")
        return

    remise = calculer_remise(montant_brut)
    net = montant_brut - remise
    mode = saisir_mode_paiement()
    frais = calculer_frais(net, mode)
    if mode == "C":
        print("Montant inscrit au cahier du client.")
    net += frais
    afficher_recapitulatif(nombre_articles, montant_brut, remise, frais, net)


if __name__ == "__main__":
    main()
