---
title: DNS
summary: Annuaire qui traduit les noms de domaine lisibles par les humains en adresses IP utilisées par les machines.
keywords: dns, résolution, zone, enregistrement
---
## Définition
Le **DNS** (*Domain Name System*) fait correspondre un nom comme `tutodecode.org` à une adresse IP. C'est une base de données répartie dans le monde entier et organisée en arbre : la racine, puis les domaines de premier niveau (`.org`, `.fr`), puis les domaines.

## Résolution
Quand on tape un nom, l'ordinateur interroge un **résolveur**, qui remonte l'arbre jusqu'au serveur qui fait autorité pour ce nom. La réponse est gardée en cache pendant une durée appelée TTL. Le DNS utilise le port 53, en UDP pour la plupart des questions et en TCP pour les grosses réponses.

## Enregistrements courants
| Type | Rôle |
| --- | --- |
| A / AAAA | Adresse IPv4 / IPv6 |
| CNAME | Alias vers un autre nom |
| MX | Serveur de courrier |
| TXT | Texte libre (vérifications, politiques) |

## Un DNS sans serveur
Sur le réseau [[logiciel:t2c-phantom]], les noms en `.t2c` ne passent pas par le DNS d'Internet : ils sont résolus localement grâce à un fichier `carnet.json` et à l'annuaire [[pair-a-pair]].

Voir aussi : [[modele-tcp-ip]].
