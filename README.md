## Question 4 — 2^64 tient-il dans un unsigned long 64 bits ?

Non. `2**64 = 18 446 744 073 709 551 616`, alors qu'un entier non signé de 64 bits est borné par `2**64 - 1 = 18 446 744 073 709 551 615`. 
## Question 5 — Guillemet fermant oublié

L'erreur est une `SyntaxError` :

```text
SyntaxError: unterminated string literal (detected at line 1)
```
## Question 10 — Provoquer des erreurs

| Erreur provoquée | Dernière ligne du message | N° de ligne | Correction |

 `SyntaxError` | `SyntaxError: unterminated string literal (detected at line 1)` | 1 | Fermer la chaîne 
 `IndentationError` | `IndentationError: unexpected indent` | 2 | Supprimer l'indentation parasite 
| `NameError` | `NameError: name 'nom_inconnu' is not defined` | 1 | Utiliser une variable définie


