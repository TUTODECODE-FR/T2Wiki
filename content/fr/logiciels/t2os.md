---
title: T2OS
summary: Système d'exploitation minimal sur clé USB, basé sur Debian, qui embarque les logiciels TUTODECODE pour suivre un cours sur n'importe quel PC.
logo: t2os.png
order: 4
status: En préparation
keywords: linux, debian, hors ligne, logiciel libre
infobox:
  Développeur: Association TUTODECODE
  Première version: Prototype alpha 0.1 (dépôt créé le 27 août 2026)
  Base: Debian 12 (bookworm)
  Construction: live-build
  Plateforme: PC x86-64, démarrage sur clé USB
  Type: Système d'exploitation [[linux|Linux]] live
  Licence: À définir (piste GPL v3)
  État: En préparation, pas encore d'image téléchargeable
---
## Présentation
**T2OS** est un système d'exploitation libre et minimal, pensé pour la clé USB. Son idée : « brancher la clé, démarrer n'importe quel PC », et retrouver T2DECODE, TDC Studio, T2C Phantom et les outils utiles pour suivre un cours.

## Historique
Le projet démarre en août 2026 sous la forme d'un prototype alpha (0.1). Debian 12 est choisi comme base pour sa stabilité, son grand choix de paquets et la simplicité de construction d'images live avec `live-build`.

## Principes
- **Clé USB d'abord** : système live démarrable, avec persistance des données sur une partition `t2os-rw`.
- **Suite TUTODECODE** incluse : [[logiciel:t2decode]], [[logiciel:tdc-studio]] et l'outil `tdc`.
- **Applications strictement utiles** : terminal, éditeur, navigateur, lecteur de documents, outils réseau légers.
- **Pas de superflu** : ni jeux, ni suites lourdes, ni cloud imposé (voir [[hors-ligne]]).
- **Identité visuelle** TUTODECODE noir et beige.

## État actuel
| Élément | Statut |
| --- | --- |
| Image live USB | Générable soi-même avec `live-build` |
| Persistance | Prise en charge |
| T2DECODE, TDC Studio | Sources incluses, compilées par `t2os-build-apps` |
| Outil `tdc` | Prêt à l'emploi |
| T2C Phantom | Emplacement réservé |

T2OS n'est **pas encore téléchargeable** en image : le dépôt fournit la chaîne de construction pour générer soi-même l'ISO.

## Licence
À définir, avec une piste [[logiciel-libre|GPL v3]] alignée sur T2DECODE et TDC Studio.
