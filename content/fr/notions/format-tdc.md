---
title: Format .tdc
summary: Langage texte conçu par TUTODECODE pour écrire des cours interactifs, avec chapitres, exemples de code et questionnaires.
keywords: tdc, dsl, cours
---
## Définition
Un fichier **.tdc** (*TUTODECODE Course DSL*) décrit un cours sous forme de texte lisible. La version actuelle du langage est la **v2**. Un cours contient un titre, une description, un niveau, une durée, des mots-clés et des **modules** (chapitres) ; chaque module peut contenir du texte en Markdown, des blocs de code et des questions.

## Exemple
```
tdc-version: 2
type: course

course "mon-cours" {
  title: "Mon premier cours"
  level: "beginner"
  duration: "1h"

  module "intro" {
    title: "Introduction"
    content: """
Le texte du chapitre, en Markdown.
"""
  }
}
```

## Outils
- [[logiciel:tdc-studio]] pour écrire un cours dans une interface graphique.
- L'outil en ligne de commande `tdc` pour vérifier un fichier.
- Une [[signature-numerique|signature]] Ed25519 prouve l'origine d'un cours.

## Dans l'écosystème TUTODECODE
Les cours de [[logiciel:t2decode]] sont écrits dans ce format, et [[logiciel:t2wiki]] construit son [index des cours](../cours/index.html) directement à partir de ces fichiers.
