"""TP 03 - Caisse multi-articles avec remise et mode de paiement."""

NOM_BOUTIQUE = "ALIMENTATION AL BARAKA"
SEUIL_REMISE_10 = 50_000
SEUIL_REMISE_5 = 20_000
TAUX_REMISE_10 = 0.10
TAUX_REMISE_5 = 0.05
TAUX_FRAIS_MOBILE = 0.01

print("=" * 36)
print(NOM_BOUTIQUE.center(36))
print("=" * 36)

nombre_articles = 0
montant_total = 0

while True:
    nom = input("Nom de l'article (vide pour terminer) : ").strip()
    if nom == "":
        break

    prix = int(input("Prix unitaire (FCFA) : "))
    quantite = int(input("Quantité : "))

    if prix <= 0 or quantite <= 0:
        print("Prix ou quantité invalide : article ignoré.")
        continue

    montant = prix * quantite
    nombre_articles += 1
    montant_total += montant
    print(f"{nom.upper():<20}{quantite:>4}{prix:>10}{montant:>12}")

if nombre_articles == 0:
    print("Aucun article saisi : pas de récapitulatif.")
else:
    if montant_total >= SEUIL_REMISE_10:
        remise = int(montant_total * TAUX_REMISE_10)
    elif montant_total >= SEUIL_REMISE_5:
        remise = int(montant_total * TAUX_REMISE_5)
    else:
        remise = 0

    net = montant_total - remise

    mode = input("Mode de paiement (E/M/C) : ").strip().upper()
    while mode not in ("E", "M", "C"):
        mode = input("Choix invalide. Mode de paiement (E/M/C) : ").strip().upper()

    frais = 0
    match mode:
        case "E":
            pass
        case "M":
            frais = int(net * TAUX_FRAIS_MOBILE)
        case "C":
            print("Montant inscrit au cahier du client.")

    net += frais

    print("-" * 36)
    print(f"Nombre d'articles : {nombre_articles}")
    print(f"Montant brut      : {montant_total} FCFA")
    print(f"Remise            : {remise} FCFA")
    print(f"Frais             : {frais} FCFA")
    print(f"Net à payer       : {net} FCFA")
