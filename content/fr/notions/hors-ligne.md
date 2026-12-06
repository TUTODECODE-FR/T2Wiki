---
title: Hors ligne d'abord
summary: Principe de conception selon lequel un logiciel doit fonctionner entièrement sans connexion à Internet.
keywords: hors ligne, air-gap, souveraineté
---
## Définition
Un logiciel **hors ligne d'abord** (*offline-first*) fonctionne complètement sans Internet. La connexion, quand elle existe, ne sert qu'à des tâches facultatives comme les mises à jour. Un poste **isolé** (*air-gapped*) va plus loin : il n'a aucun lien réseau avec l'extérieur.

## Pourquoi c'est important
- **Égalité d'accès** : une salle de classe, un internat ou un territoire mal couvert n'empêche pas d'apprendre.
- **Vie privée** : sans connexion, aucune donnée ne quitte la machine, aucun pistage n'est possible.
- **Durabilité** : le logiciel continue de fonctionner même si un service en ligne ferme.

## En pratique
Tout ce dont le logiciel a besoin est livré avec lui : contenus, polices, images, moteur de recherche. Les échanges entre machines passent par le réseau local ou par un réseau [[pair-a-pair]] plutôt que par un serveur distant.

## Dans l'écosystème TUTODECODE
Tous les logiciels de l'association suivent ce principe : [[logiciel:t2decode]] fonctionne sans compte ni connexion, son assistant repose sur un [[llm-local|modèle de langage local]], [[logiciel:t2os]] tient sur une clé USB, et [[logiciel:t2wiki]] est un site statique lisible depuis un disque.
