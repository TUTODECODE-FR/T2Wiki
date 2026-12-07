---
title: Signature numérique
summary: Preuve mathématique qu'un fichier vient bien de son auteur et n'a pas été modifié.
keywords: signature, ed25519, hachage, sha-256, intégrité
---
## Définition
Une **signature numérique** est calculée à partir d'un fichier et d'une **clé privée**. N'importe qui peut la vérifier avec la **clé publique** correspondante. Si le fichier change d'un seul octet, la vérification échoue.

## Hachage
Avant de signer, on calcule souvent l'**empreinte** (ou *hash*) du fichier avec une fonction comme SHA-256. Cette empreinte de taille fixe change complètement au moindre changement du fichier. Comparer l'empreinte d'un téléchargement à celle publiée par l'éditeur permet déjà de vérifier son intégrité.

## Ed25519
**Ed25519** est un algorithme de signature sur courbe elliptique, rapide, aux clés courtes (32 octets) et difficile à mal utiliser. Il est très répandu dans les outils modernes, de SSH aux réseaux [[pair-a-pair]].

## Dans l'écosystème TUTODECODE
- [[logiciel:tdc-studio]] signe les cours au [[format-tdc|format .tdc]] avec Ed25519.
- [[logiciel:t2c-phantom]] signe chaque site publié : l'adresse `.t2c` est dérivée de la clé publique de l'éditeur, et chaque pair vérifie la signature avant de servir le site.
- [[logiciel:t2decode]] vérifie au démarrage les empreintes SHA-256 de ses propres fichiers.

Voir aussi : [[chiffrement]].
