---
title: T2DECODE
summary: Application libre pour apprendre les réseaux, Linux et la cybersécurité, entièrement hors ligne, sans compte et sans collecte de données.
logo: t2decode.png
order: 1
status: Disponible
keywords: hors ligne, cours, flutter, tdc, ollama, logiciel libre
infobox:
  Développeur: Association TUTODECODE
  Première version publique: 2026 (dépôt créé le 7 avril 2026)
  Dernière version: 1.0.11
  Écrit en: Dart (Flutter)
  Plateformes: Windows, macOS, Linux, Android
  Type: Application éducative hors ligne
  Licence: GNU GPL v3 (code), CC BY-NC-SA 4.0 (cours)
  Langue: Français
  Site: [tutodecode.org/t2decode](https://tutodecode.org/t2decode/)
  Dépôt: [GitHub](https://github.com/TUTODECODE-FR/T2DECODE)
---
## Présentation
**T2DECODE** est l'application phare de l'association TUTODECODE. Elle réunit dans un seul logiciel de quoi apprendre et s'entraîner en informatique technique, y compris dans une salle sans accès à Internet. Elle ne demande aucun compte, n'affiche aucune publicité et n'envoie aucune donnée : c'est une application [[hors-ligne|hors ligne d'abord]].

## Historique
Le dépôt public est créé en avril 2026. L'application est publiée par versions successives (1.0.10 puis 1.0.11 en décembre 2026). Les cours, d'abord stockés dans un fichier JSON, sont ensuite réécrits au [[format-tdc|format .tdc]], ce qui permet à chacun d'écrire ses propres cours avec [[logiciel:tdc-studio]].

## Fonctionnalités
| Module | Contenu |
| --- | --- |
| Cours | Réseaux, systèmes, Linux et sécurité, avec des cas réels et des questionnaires. Voir l'[index des cours](../cours/index.html). |
| Simulations | Scan, ping, traceroute, attaques et défenses, préparation aux CTF, sur des données synthétiques : aucun scan réel n'est lancé. |
| Terminal Linux | Terminal d'entraînement pour pratiquer les commandes [[linux|Linux]] et bash sans toucher au système. |
| Outils | Calcul de sous-réseaux IPv4/IPv6, chmod, cron, vérification d'empreintes. |
| Cryptographie | AES, RSA et fonctions de hachage, pas à pas (voir [[chiffrement]]). |
| Assistant local | Optionnel : si Ollama est installé sur l'ordinateur, il répond à partir des cours. Rien ne sort de la machine (voir [[llm-local]]). |
| Vos cours | Cours personnalisés au [[format-tdc|format .tdc]], écrits avec [[logiciel:tdc-studio]]. |

L'application peut aussi recevoir des cours par le réseau [[logiciel:t2c-phantom]], à l'adresse `cours.t2c`.

## Plateformes
- **Windows 10/11** (64 bits) : installateur signé ou version portable.
- **macOS 10.15+** : Mac App Store ou image disque notarisée.
- **Linux** (64 bits) : Snap (`sudo snap install t2decode`) ou archive .tar.gz.
- **Android 7.0+** : Google Play, F-Droid ou APK.

Tous les liens sont sur [tutodecode.org/telecharger](https://tutodecode.org/telecharger/).

## Licence
Le code est un [[logiciel-libre|logiciel libre]] sous GNU GPL v3. Les cours, quiz, labs et fiches sont sous CC BY-NC-SA 4.0. Le nom et le logo sont réservés à l'association : une version modifiée doit changer de nom.

## Liens
- [Dépôt principal sur GitHub](https://github.com/TUTODECODE-FR/T2DECODE)
- Miroirs : [GitLab](https://gitlab.com/tutodecode-org/T2DECODE), [SourceForge](https://sourceforge.net/projects/t2decode/)
- [Présentation sur tutodecode.org](https://tutodecode.org/t2decode/)
