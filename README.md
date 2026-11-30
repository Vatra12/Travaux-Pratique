# TP 05 

## Question 8 

Un tuple est immuable : on ne peut pas modifier directement son troisième élément. On remplace le tuple dans la liste (la liste, elle, est modifiable) : on cherche la position de l'article, puis on écrit `stock[position] = (nom, prix, quantite - vendue)`.

## Question 10 — 

J'ai utilisé `sorted`, qui renvoie une nouvelle liste et laisse le stock d'origine intact. Avec `sort`, le tri se ferait en place : la liste reçue serait modifiée (et `sort` renvoie `None`), ce qui violerait la consigne « sans modifier le stock ».

## Question 11 — 

Oui : `vendre` modifie la liste reçue en place, en remplaçant le tuple de l'article vendu. Sa docstring l'indique explicitement : « Modifie le stock en place. »
