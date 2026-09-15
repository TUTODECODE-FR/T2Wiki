---
id: "algorithms-thinking"
title: "Algorithmes : Penser Comme une Machine"
description: "Big-O, tri, recherche, graphes, programmation dynamique. Résoudre des problèmes complexes avec élégance. Prépare-toi aux entretiens tech."
category: "programming"
level: "intermediate"
duration: "6h"
keywords:
  - "algorithmes"
  - "Big-O"
  - "complexité"
  - "tri"
  - "graphes"
  - "DP"
  - "entretiens"
  - "LeetCode"
source: "T2DECODE"
---


## Big-O : L'Art de Mesurer l'Efficacité

# Le Code qui a Planté le Datacenter

Un dev junior écrit une fonction pour trouver les doublons dans une liste de 100 000 utilisateurs. Le code fonctionne parfaitement en test avec 100 utilisateurs.

En production, le serveur répond... jamais. 4 heures de downtime.

Sa solution ? Une double boucle imbriquée. O(n²). Avec 100 000 éléments, ça fait **10 milliards d'opérations**.

---

## Big-O : La Complexité en Fonction des Données

```
O(1) Constant → Accès à un tableau par index
 Toujours aussi rapide, quelle que soit la taille

O(log n) Logarithmique → Recherche binaire dans un tableau trié
 100 éléments : 7 ops. 1 million : 20 ops !

O(n) Linéaire → Parcourir une liste une fois
 2x plus d'éléments = 2x plus de temps

O(n log n) Quasi-linéaire → Merge Sort, Heap Sort
 Le meilleur tri possible en général

O(n²) Quadratique → Double boucle imbriquée
 10x plus d'éléments = 100x plus de temps

O(2ⁿ) Exponentiel → Problèmes NP (voyageur de commerce)
 40 éléments = 1 billion d'opérations
```

```
Visuellement (n = nombre d'éléments) :

 O(2ⁿ) 
 |
 | O(n²)
 | /
 | /
 | / O(n log n)
 | / /
 | / / O(n)
 |/ / /
 | / / O(log n)
 | / /--
 | / / O(1) 
 +> n
```

---

## Trouver les Doublons : 4 Solutions Comparées

```python
from typing import list

# O(n²) — La solution du junior qui plante la prod
def doublons_naive(lst: list) -> set:
 doublons = set()
 for i in range(len(lst)):
 for j in range(i + 1, len(lst)): # Boucle dans une boucle = n²
 if lst[i] == lst[j]:
 doublons.add(lst[i])
 return doublons
# 100 000 éléments → ~5 milliards d'opérations

# O(n log n) — Tri puis comparaison
def doublons_tri(lst: list) -> set:
 trie = sorted(lst) # O(n log n)
 doublons = set()
 for i in range(1, len(trie)): # O(n)
 if trie[i] == trie[i-1]:
 doublons.add(trie[i])
 return doublons
# 100 000 éléments → ~1.7 million d'opérations

# O(n) — Table de hachage
def doublons_optimal(lst: list) -> set:
 vus = set()
 doublons = set()
 for element in lst: # Une seule passe = O(n)
 if element in vus: # Lookup set = O(1)
 doublons.add(element)
 vus.add(element)
 return doublons
# 100 000 éléments → 100 000 opérations
```

---

## Programmation Dynamique : Mémoïser pour Ne Pas Recalculer

```python
# Fibonacci naïf : O(2ⁿ)
def fib_naive(n):
 if n <= 1: return n
 return fib_naive(n-1) + fib_naive(n-2)
# fib(40) → 2 milliards d'appels récursifs !

# Fibonacci avec mémoïsation : O(n)
from functools import lru_cache

@lru_cache(maxsize=None) # Cache automatique
def fib_memo(n):
 if n <= 1: return n
 return fib_memo(n-1) + fib_memo(n-2)
# fib(40) → 40 appels. Chaque résultat calculé une seule fois.
print(fib_memo(100)) # 354224848179261915075 — instantané !
```
