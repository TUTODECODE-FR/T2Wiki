---
id: "docker-intro"
title: "Docker : Déployer Sans Friction"
description: "L'outil qui a sauvé des milliers de développeurs du cauchemar 'Ça marche sur ma machine'. Conteneurisation from scratch."
category: "devops"
level: "intermediate"
duration: "4h"
keywords:
  - "docker"
  - "conteneurs"
  - "devops"
  - "deploiement"
  - "microservices"
source: "T2DECODE"
---


## Fondamentaux de la Conteneurisation

# Fondamentaux de la Conteneurisation

La conteneurisation résout le problème fondamental de la parité entre les environnements de développement, de staging et de production. Docker standardise le déploiement en encapsulant l'application et l'intégralité de ses dépendances (bibliothèques système, runtime) dans un artefact immuable.

---

## Architecture : Conteneurs vs Machines Virtuelles

Les conteneurs diffèrent radicalement des machines virtuelles (VM) par leur rapport au noyau du système hôte (kernel).

| Caractéristique | Machine Virtuelle | Conteneur Docker |
|----------------|----------|-------------|
| **Isolation** | Hyperviseur + OS complet | Namespaces Linux + Cgroups |
| **Empreinte** | Gigaoctets (GB) | Mégaoctets (MB) |
| **Démarrage** | Minutes | Millisecondes |

En partageant le noyau hôte, Docker supprime l'overhead matériel tout en garantissant l'isolation des processus (PID namespace) et du réseau (Network namespace).

---

## Concepts Fondamentaux

1. **Image** : Artefact statique en lecture seule, construit en couches (layers) via un `Dockerfile`.
2. **Conteneur** : Instance d'exécution éphémère d'une image, avec une fine couche de lecture/écriture (Copy-on-Write).
3. **Registry** : Dépôt centralisé d'images (ex: Docker Hub, AWS ECR, GitLab Registry).
