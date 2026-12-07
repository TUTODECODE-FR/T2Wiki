---
title: Modèle de langage local
summary: Intelligence artificielle conversationnelle qui s'exécute entièrement sur l'ordinateur de l'utilisateur, sans service en ligne.
keywords: ollama, ia, llm
---
## Définition
Un **modèle de langage** (LLM) est un programme d'intelligence artificielle entraîné à produire du texte. Un modèle **local** tourne sur l'ordinateur de l'utilisateur au lieu d'un serveur distant : les questions posées ne quittent jamais la machine.

## Outils
**Ollama** est un logiciel libre qui télécharge et exécute des modèles ouverts (Llama, Mistral, Qwen, Phi…) et les rend accessibles par une petite interface HTTP sur l'ordinateur lui-même (`localhost`).

## Avantages et limites
- **Vie privée** et fonctionnement [[hors-ligne|hors ligne]] une fois le modèle installé.
- Les petits modèles tiennent sur un ordinateur ordinaire, mais répondent moins bien que les grands ; ils peuvent se tromper.

## Dans l'écosystème TUTODECODE
L'assistant facultatif de [[logiciel:t2decode]] utilise Ollama s'il est installé, et répond à partir des cours de l'application.
