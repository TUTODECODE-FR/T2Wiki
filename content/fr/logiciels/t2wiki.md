---
title: T2Wiki
summary: Le wiki pédagogique de l'association TUTODECODE, publié sur le réseau T2C Phantom et lisible hors ligne.
logo: tutodecode.png
order: 5
status: En développement
keywords: hors ligne, p2p, cours, logiciel libre
infobox:
  Développeur: Association TUTODECODE
  Première version: 0.1 (décembre 2026)
  Écrit en: Python (générateur), HTML, CSS
  Diffusion: Réseau [[logiciel:t2c-phantom]], fichiers statiques
  Type: Wiki statique
  Langues: Français, anglais
  Licence: GNU GPL v3 (code), CC BY-SA 4.0 (textes)
  Dépôt: [GitHub](https://github.com/TUTODECODE-FR/T2Wiki)
---
## Présentation
**T2Wiki** est le site que vous lisez. Il décrit chaque logiciel de l'association à la manière d'un article d'encyclopédie, référence tous les cours de [[logiciel:t2decode]] et explique les notions de base dans des pages reliées entre elles.

## Fonctionnement
Un petit générateur écrit en Python, sans aucune dépendance, transforme des fichiers Markdown et le catalogue de cours de T2DECODE en pages HTML statiques. Le site n'utilise ni serveur d'application, ni base de données, ni ressource externe : il fonctionne [[hors-ligne|hors ligne]], depuis un disque, une clé USB ou le réseau [[logiciel:t2c-phantom]], où il est publié comme un site `.t2c` signé.

L'index des cours est reconstruit à partir des fichiers [[format-tdc|.tdc]] de T2DECODE : quand un cours est ajouté à l'application, il apparaît dans le wiki à la génération suivante.

## Contribuer
Chaque article est un fichier Markdown du dossier `content/`. Une proposition passe par une demande de fusion, relue avant publication. Les liens entre pages s'écrivent `[[notion]]`, `[[logiciel:nom]]` ou `[[cours:identifiant]]`, et le générateur refuse de publier un lien cassé.

## Licence
Code du générateur sous GNU GPL v3, textes sous CC BY-SA 4.0. Les fiches de cours reprennent des extraits du catalogue de T2DECODE et restent sous CC BY-NC-SA 4.0.
