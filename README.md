# TP 02 — Ticket de caisse

## Question 5 — Saisie de 850,5 pour le prix

`int()` n'accepte que des chiffres entiers. Avec `850,5`, la virgule n'est pas un chiffre valide, ce qui lève :

```text
ValueError: invalid literal for int() with base 10: '850,5'
```

La dernière ligne du message est donc `ValueError: invalid literal for int() with base 10: '850,5'`. Pour accepter un prix décimal, il faudrait utiliser `float()` (et remplacer la virgule par un point).

## Question 6 — Retirer `int()` autour de la quantité

En saisissant `6`, `input()` renvoie la chaîne `"6"`. Le programme ne s'arrête pas à la saisie (une chaîne est acceptée), mais à la ligne du calcul :

```python
montant_brut = prix_unitaire * quantite
```

qui lève :

```text
TypeError: unsupported operand type(s) for *: 'int' and 'str'
```

Il s'arrête là et pas plus tôt parce que `input()` accepte n'importe quelle chaîne ; c'est seulement la multiplication d'un entier par une chaîne qui est invalide. La conversion `int()` a ensuite été remise.
