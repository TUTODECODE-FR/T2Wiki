---
id: "python-advanced"
title: "Python Avancé : Automatise Tout ce qui est Répétitif"
description: "Décorateurs, générateurs, async/await, manipulation de fichiers, web scraping, automation système. Python comme un vrai dev."
category: "programming"
level: "intermediate"
duration: "5h"
keywords:
  - "python"
  - "async"
  - "décorateurs"
  - "générateurs"
  - "scraping"
  - "automation"
  - "avancé"
source: "T2DECODE"
---


## Décorateurs : Le Superpower Caché de Python

# Les Décorateurs : Modifier une Fonction Sans la Toucher

Un décorateur, c'est une fonction qui **enveloppe** une autre fonction pour lui ajouter du comportement — sans modifier son code source.

C'est le principe ouvert/fermé en pratique : ouvert à l'extension, fermé à la modification.

---

## Anatomie d'un Décorateur

```python
# Sans décorateur — mesurer le temps manuellement
import time

def charger_donnees():
 debut = time.time()
 # ... le vrai travail ...
 time.sleep(0.5) # simulation
 fin = time.time()
 print(f"Temps : {fin - debut:.3f}s")

# Problème : si j'ai 20 fonctions à chronométrer, je répète ça 20 fois.
# Solution : un décorateur.

def chronometre(func):
 """Décorateur qui mesure le temps d'exécution."""
 import functools

 @functools.wraps(func) # Préserve le nom et la docstring de func
 def wrapper(*args, **kwargs):
 debut = time.time()
 resultat = func(*args, **kwargs) # Appel de la vraie fonction
 duree = time.time() - debut
 print(f"⏱ {func.__name__}() : {duree:.3f}s")
 return resultat

 return wrapper

# Application du décorateur
@chronometre
def charger_donnees():
 time.sleep(0.5)
 return {"status": "ok"}

@chronometre
def traiter_fichier(chemin: str):
 time.sleep(0.2)
 return f"Traité : {chemin}"

# Utilisation normale
charger_donnees() # ⏱ charger_donnees() : 0.500s
traiter_fichier('data.csv') # ⏱ traiter_fichier() : 0.200s
```

---

## Décorateurs Avec Arguments

```python
def retry(max_tentatives=3, delai=1.0):
 """Décorateur : réessaie automatiquement en cas d'erreur."""
 def decorateur(func):
 @functools.wraps(func)
 def wrapper(*args, **kwargs):
 for tentative in range(1, max_tentatives + 1):
 try:
 return func(*args, **kwargs)
 except Exception as e:
 if tentative == max_tentatives:
 raise # Relève l'exception si max atteint
 print(f"Tentative {tentative}/{max_tentatives} échouée : {e}")
 time.sleep(delai)
 return wrapper
 return decorateur

@retry(max_tentatives=5, delai=2.0)
def appel_api_instable():
 import random
 if random.random() < 0.7: # 70% de chance d'échec
 raise ConnectionError("Serveur indisponible")
 return "Succès !"

print(appel_api_instable()) # Réessaie jusqu'à 5 fois automatiquement
```

---

## Générateurs : Traiter l'Infini Sans Saturer la RAM

```python
# Problème : lire un fichier de 10 Go en mémoire
with open('mega_fichier.csv') as f:
 lignes = f.readlines() # Charge 10 Go en RAM. Crash garanti.

# Solution : un générateur qui lit ligne par ligne
def lire_par_batch(chemin: str, batch_size: int = 1000):
 """Générateur : lit le CSV par blocs de 1000 lignes."""
 batch = []
 with open(chemin) as f:
 for i, ligne in enumerate(f):
 batch.append(ligne.strip())
 if len(batch) == batch_size:
 yield batch # Pause ici, reprend au prochain next()
 batch = []
 if batch: # Dernier batch incomplet
 yield batch

# Utilisation : seulement 1000 lignes en RAM à la fois
for batch in lire_par_batch('mega_fichier.csv'):
 traiter(batch)
 # Le batch précédent est libéré de la RAM automatiquement
```
