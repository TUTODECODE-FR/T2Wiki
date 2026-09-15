---
id: "sql-basics"
title: "SQL : Parler aux Bases de Données"
description: "Apprenez le langage universel des données. De SELECT * aux requêtes optimisées qui ne font pas pleurer le DBA."
category: "sql"
level: "beginner"
duration: "4h"
keywords:
  - "sql"
  - "database"
  - "mysql"
  - "postgresql"
  - "requetes"
source: "T2DECODE"
---


## Principes des Bases de Données Relationnelles

# Principes des Bases de Données Relationnelles

SQL (Structured Query Language) est le langage déclaratif standard pour l'interaction avec les systèmes de gestion de bases de données relationnelles (SGBDR). Une compréhension approfondie de SQL est impérative pour garantir l'intégrité, la sécurité et les performances d'accès aux données.

---

## Architecture Relationnelle

Le modèle relationnel repose sur la structuration stricte des données en tables, reliées par des contraintes cryptographiques d'intégrité référentielle.

- **Clé Primaire (Primary Key)** : Identifiant unique et immuable d'un enregistrement (souvent indexé par défaut via B-Tree).
- **Clé Étrangère (Foreign Key)** : Référence stricte vers une clé primaire d'une autre table, garantissant l'intégrité relationnelle et interdisant les états orphelins.

---

## Opérations CRUD et Bonnes Pratiques

| Opération | Commande SQL | Impact | Tolérance à l'erreur |
|-----------|--------------|--------|----------|
| **Create** | `INSERT` | Ajout d'états | Haute (rejet par contraintes) |
| **Read** | `SELECT` | Lecture seule | Modérée (risque de full table scan) |
| **Update** | `UPDATE` | Mutation d'états| Critique (WHERE obligatoire) |
| **Delete** | `DELETE` | Suppression | Très critique (WHERE obligatoire) |

**Avertissement de production :** Toute opération de mutation (`UPDATE`, `DELETE`) doit systématiquement être précédée d'un `SELECT` exploitant la même clause `WHERE`, afin de valider le scope de la transaction avant exécution.
