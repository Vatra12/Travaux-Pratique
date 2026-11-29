# TP 03 — Caisse multi-articles

## Question 7 — `while` ou `for` pour la saisie ?

J'ai utilisé `while`, car le nombre d'articles n'est pas connu à l'avance : on répète la saisie jusqu'à ce que l'utilisateur valide un nom vide (sentinelle). Un `for` supposerait un nombre d'itérations fixé dès le départ.

## Question 8 — Nom vide dès le premier article

Si l'on valide un nom vide au premier article, une version naïve afficherait quand même un récapitulatif avec 0 article, un montant brut nul et une remise nulle : ce n'est pas sensé. Le programme a été corrigé : quand `nombre_articles == 0`, il affiche « Aucun article saisi : pas de récapitulatif. » et n'affiche pas le bas du ticket.
