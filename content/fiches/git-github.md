---
id: "git-github"
title: "Git & GitHub : Maîtriser le Temps"
description: "Ne perdez plus jamais votre code. Apprenez le versioning qui sauve des carrières et des projets."
category: "devops"
level: "beginner"
duration: "3h"
keywords:
  - "git"
  - "github"
  - "versioning"
  - "collaboration"
  - "branches"
source: "T2DECODE"
---


## Système de Versionning et Collaboration

# Système de Versionning Distribué

Git est le standard de l'industrie pour le contrôle de version distribué (VCS). Il garantit la traçabilité des modifications, permet la collaboration asynchrone sur une même base de code, et fournit les mécanismes nécessaires à l'intégration continue (CI).

Contrairement aux systèmes centralisés (SVN), Git clone l'intégralité du dépôt et de son historique en local, rendant les opérations cryptographiquement sécurisées et extrêmement rapides.

---

## Modèle Conceptuel : Les 3 Zones

L'architecture de Git repose sur la transition d'états entre trois zones distinctes :

```
 Working Directory → Staging Area (Index) → Repository (HEAD)
 (Fichiers locaux)   (Fichiers indexés)     (Historique figé)

       [git add]             [git commit]
```

L'index (Staging Area) permet une granularité fine : il isole précisément les modifications qui constitueront la prochaine transaction atomique (commit), sans obliger à valider l'ensemble du répertoire de travail.

---

## Conventions de Commit

La lisibilité de l'historique est critique pour le debug (via `git bisect`) et la génération de changelogs. La norme **Conventional Commits** est largement adoptée :

```text
feat: ajout du middleware d'authentification JWT
fix: résolution du memory leak sur la route /export
docs: mise à jour du diagramme d'architecture
refactor: optimisation de l'algorithme de tri O(n log n)
```
