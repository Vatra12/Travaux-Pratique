
NOM_BOUTIQUE = "ALIMENTATION AL BARAKA"
TAUX_REMISE = 0.05  


nom_client = input("Nom du client : ").strip().title()
article = input("Nom de l'article : ").upper()
prix_unitaire = int(input("Prix unitaire (FCFA) : "))
quantite = int(input("Quantite achetee : "))

montant_brut = prix_unitaire * quantite


remise = int(montant_brut * TAUX_REMISE)

net_a_payer = montant_brut - remise


print("=" * 36)
print(f"{NOM_BOUTIQUE:^36}")
print("=" * 36)
print(f"Client : {nom_client:<26}")
print("-" * 36)
print(f"{'Article':<15}: {article:>19}")
print(f"{'Prix unitaire':<15}: {prix_unitaire:>14} FCFA")
print(f"{'Quantite':<15}: {quantite:>19}")
print(f"{'Montant brut':<15}: {montant_brut:>14} FCFA")
print(f"{'Remise (5 %)':<15}: {remise:>14} FCFA")
print("-" * 36)
print(f"{'NET À PAYER':<15}: {net_a_payer:>14} FCFA")
print("=" * 36)
print(f"{'Jazakoumoullahou Khayran !':^36}")