---
title: TDC Studio
summary: Éditeur visuel pour écrire, valider et signer des cours au format .tdc, lisibles dans T2DECODE. Fait partie de la suite TDC-SDK.
logo: tdc-studio.png
order: 2
status: Disponible
keywords: tdc, cours, signature, ed25519, logiciel libre
infobox:
  Développeur: Association TUTODECODE
  Première version: 2026 (dépôt créé le 15 août 2026)
  Dernière version: 2.0.0.1 (suite TDC-SDK)
  Écrit en: Dart (Flutter)
  Plateformes: macOS, Windows, Linux
  Type: Éditeur de cours (IDE)
  Licence: GNU GPL v3
  Format: [[format-tdc|.tdc (TDC DSL v2)]]
  Dépôt: [GitHub](https://github.com/TUTODECODE-FR/tdc-sdk)
---
## Présentation
**TDC Studio** est l'éditeur de cours de l'association TUTODECODE. Il permet à un enseignant, un formateur ou un élève d'écrire un cours au [[format-tdc|format .tdc]], de le vérifier puis de le distribuer pour qu'il s'ouvre dans [[logiciel:t2decode]].

Il fait partie de la **suite TDC-SDK**, qui réunit la spécification du format, un outil en ligne de commande et une extension pour Visual Studio Code.

## Historique
Le dépôt TDC-SDK est créé en août 2026. La première suite (tdc-sdk 1.0.0) est suivie de la version 2.0.0.1, qui accompagne la version 2 du langage de cours (TDC DSL v2).

## Fonctionnalités
- Formulaire guidé pour créer un cours sans connaître la syntaxe.
- Éditeur avec numérotation des lignes et diagnostic de syntaxe en temps réel.
- [[signature-numerique|Signature cryptographique]] Ed25519 des cours.
- Sélecteur parmi plus de 250 icônes.
- Aperçu « apprenant » identique à l'affichage dans T2DECODE.

## La suite TDC-SDK
| Élément | Rôle |
| --- | --- |
| TDC Studio | Éditeur visuel autonome. |
| `tdc` | Outil en ligne de commande : vérifie un cours, affiche ses métadonnées et son statut de signature, convertit un ancien fichier JSON en .tdc v2. |
| Extension VS Code | Coloration, extraits de code et validation dans Visual Studio Code. |
| `TDC_SPEC.md` | Spécification formelle de la grammaire .tdc v2. |

## Plateformes
Application native pour macOS (.app), Windows (.exe) et Linux, compilée avec Flutter.

## Licence
[[logiciel-libre|Logiciel libre]] sous GNU GPL v3.

## Liens
- [Dépôt TDC-SDK sur GitHub](https://github.com/TUTODECODE-FR/tdc-sdk)
- Miroir : [GitLab](https://gitlab.com/tutodecode-org/tdc-sdk)
