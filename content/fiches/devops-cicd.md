---
id: "devops-cicd"
title: "DevOps & CI/CD : Du Code à la Prod Sans Stress"
description: "GitHub Actions, Docker, pipelines automatisés, tests, déploiement continu. Comment les équipes pros livrent du code fiable chaque jour."
category: "devops"
level: "intermediate"
duration: "5h"
keywords:
  - "devops"
  - "CI/CD"
  - "GitHub Actions"
  - "Docker"
  - "pipeline"
  - "déploiement"
  - "automatisation"
source: "T2DECODE"
---


## CI/CD : Livrer du Code sans Prier

# Le Vendredi à 17h — Ou Comment Ne Plus Avoir Peur de Déployer

Dans une équipe sans CI/CD, le déploiement ressemble à ça :

```
Vendredi 16h45.
"Bon, on déploie ?"
"Euh... avec la feature de Marie qui n'est pas finie ?"
"On attendra lundi."
*Lundi matin : 3 hotfixes urgents + conflits partout*
```

Avec CI/CD, chaque commit en main est testé, validé, et déployé automatiquement en moins de 10 minutes. Les vendredis redeviennent des vendredis.

---

## CI vs CD : La Nuance

```
CI — Continuous Integration
→ Chaque push déclenche : compilation + tests + analyse de code
→ Si un test rate : le merge est bloqué. Jamais de code cassé en main.
→ Outils : GitHub Actions, GitLab CI, Jenkins

CD — Continuous Delivery / Deployment
→ Delivery : build automatique prêt à déployer (humain appuie sur 'Go')
→ Deployment : déploiement automatique en production (zéro intervention humaine)

Chaîne complète :
Commit → Tests → Build → Staging → [validation] → Production
```

---

## GitHub Actions : Pipeline en YAML

```yaml
# .github/workflows/ci.yml
name: CI Pipeline

on: # Déclencheurs
 push:
 branches: [main, develop]
 pull_request:
 branches: [main]

jobs:
 test:
 runs-on: ubuntu-latest # Runner GitHub gratuit

 steps:
 - name: Checkout du code
 uses: actions/checkout@v4

 - name: Setup Python
 uses: actions/setup-python@v4
 with:
 python-version: '3.12'

 - name: Installation des dépendances
 run: pip install -r requirements.txt

 - name: Linting (qualité de code)
 run: flake8 . --max-line-length=100

 - name: Tests unitaires
 run: pytest tests/ -v --cov=src --cov-report=xml

 - name: Publication du rapport de couverture
 uses: codecov/codecov-action@v3

 build-docker:
 needs: test # Ne build que si les tests passent
 runs-on: ubuntu-latest

 steps:
 - uses: actions/checkout@v4

 - name: Build image Docker
 run: docker build -t tutodecode:${{ github.sha }} .

 - name: Push sur registry
 run: |
 echo ${{ secrets.DOCKER_PASSWORD }} | docker login -u ${{ secrets.DOCKER_USERNAME }} --password-stdin
 docker push tutodecode:${{ github.sha }}
```

---

## Stratégies de Déploiement

```
Blue/Green Deployment
→ 2 environnements identiques (Blue=actif, Green=en attente)
→ Nouvelle version déployée sur Green
→ Traffic basculé instantanément vers Green
→ Blue garde l'ancienne version → rollback en 1 seconde

Canary Release
→ 5% du trafic → Nouvelle version
→ Si OK après 30min → 20% → 50% → 100%
→ Détection précoce des bugs sans impacter tous les users

Rolling Update (Kubernetes)
→ Mise à jour pod par pod
→ Toujours X instances disponibles pendant la mise à jour
→ Zéro downtime garanti
```
