---
id: "regex-mastery"
title: "Regex : Dompter le Texte en Une Ligne"
description: "Les expressions régulières semblent incompréhensibles — jusqu'au jour où tu les maîtrises. Validation, extraction, remplacement : le superpouvoir caché."
category: "programming"
level: "beginner"
duration: "2h30"
keywords:
  - "regex"
  - "expressions régulières"
  - "parsing"
  - "validation"
  - "grep"
  - "sed"
  - "texte"
source: "T2DECODE"
---


## Regex : De '???' à 'ÉVIDEMMENT !'

# La Première Fois que j'ai Vu une Regex

```
^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$
```

Ma réaction à l'époque : *"Quelqu'un a appuyé sur le clavier avec le coude."*

Dix ans plus tard, je lis cette regex en 3 secondes et je la comprends parfaitement. Les regex c'est un langage — et comme tout langage, quelques règles suffisent.

---

## Les Briques Fondamentales

```
CARACTÈRES LITTÉRAUX
abc → Correspond exactement à "abc"

MÉTACARACTÈRES (caractères spéciaux)
. → N'importe quel caractère (sauf newline)
\d → Un chiffre (0-9)
\w → Un caractère de mot (a-z, A-Z, 0-9, _)
\s → Un espace (espace, tab, newline)
\D \W \S → L'inverse (NON-chiffre, NON-mot, NON-espace)

CLASSES DE CARACTÈRES
[abc] → a, b, ou c
[a-z] → N'importe quelle lettre minuscule
[^abc] → Tout SAUF a, b, c (^ = négation dans [])
[0-9A-F] → Chiffre hex (0-9 ou A-F)

QUANTIFICATEURS
* → 0 ou plusieurs fois
+ → 1 ou plusieurs fois
? → 0 ou 1 fois (optionnel)
{3} → Exactement 3 fois
{2,5} → Entre 2 et 5 fois
{3,} → 3 fois ou plus

ANCRES
^ → Début de ligne
$ → Fin de ligne
\b → Frontière de mot

GROUPES
(abc) → Groupe capturant
(?:abc) → Groupe non-capturant
a|b → a OU b
```

---

## Décryptage de la Regex Email

```
^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$

 Caractères Domaine Extension (2 chars min)
 valides pour valides (.fr, .com, .io...)
 la partie Séparateur
 locale littéral @
 Début de ligne

Découpé :
^ → Début
[a-zA-Z0-9._%+-]+ → Partie locale (alice.martin+pro)
@ → Le @
[a-zA-Z0-9.-]+ → Nom de domaine (tutodecode)
\. → Point littéral (\. = échapper le .)
[a-zA-Z]{2,} → Extension de 2+ lettres (fr, com, org)
$ → Fin
```
