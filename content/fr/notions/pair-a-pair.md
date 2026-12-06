---
title: Réseau pair-à-pair
summary: Organisation d'un réseau où chaque machine est à la fois client et serveur, sans point central obligatoire.
keywords: p2p, dht, libp2p, réseau
---
## Définition
Dans un réseau **pair-à-pair** (en anglais *peer-to-peer*, abrégé P2P), chaque ordinateur, appelé **pair**, peut à la fois demander et fournir des données. Il s'oppose au modèle **client-serveur**, où tous les clients s'adressent à un serveur central.

## Comment les pairs se trouvent
Sans serveur central, il faut un moyen de savoir qui possède quoi. La solution la plus répandue est la **table de hachage distribuée** (DHT) : chaque pair garde une petite partie de l'annuaire, et une requête saute de pair en pair jusqu'à la bonne réponse. Kademlia est l'algorithme de DHT le plus utilisé ; il mesure la « distance » entre deux identifiants avec un OU exclusif.

Sur un réseau local, les pairs peuvent aussi se découvrir par diffusion (mDNS, UDP), sans aucun accès à Internet.

## Avantages et limites
- **Résilience** : la panne d'une machine n'arrête pas le réseau.
- **Hors ligne** : un réseau local suffit (voir [[hors-ligne]]).
- **Confiance** : n'importe qui peut rejoindre le réseau, d'où l'importance du [[chiffrement]] et des [[signature-numerique|signatures]] pour vérifier ce qu'on reçoit.

## Dans l'écosystème TUTODECODE
[[logiciel:t2c-phantom]] est un réseau pair-à-pair construit sur libp2p et Kademlia. Il diffuse les cours de [[logiciel:t2decode]] et des sites comme [[logiciel:t2wiki]].

Voir aussi : [[modele-tcp-ip]], [[dns]].
