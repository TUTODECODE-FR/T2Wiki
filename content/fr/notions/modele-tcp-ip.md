---
title: Modèle TCP/IP
summary: Découpage en couches des protocoles qui font fonctionner Internet et les réseaux locaux.
keywords: réseau, tcp/ip, osi, protocoles, routage
---
## Définition
Le **modèle TCP/IP** décrit comment des données voyagent d'une machine à une autre en les faisant passer par des **couches**, chacune avec son rôle. Le **modèle OSI**, plus théorique, en compte sept.

## Les couches
| Couche TCP/IP | Rôle | Exemples |
| --- | --- | --- |
| Application | Ce que l'utilisateur utilise | HTTP, [[dns|DNS]], SSH |
| Transport | Acheminer entre deux programmes | TCP (fiable), UDP (rapide) |
| Internet | Acheminer entre deux machines, à travers les routeurs | IPv4, IPv6 |
| Accès réseau | Transmettre sur le support physique | Ethernet, Wi-Fi |

Chaque couche ajoute son en-tête aux données : c'est l'**encapsulation**.

## Pour aller plus loin
Les protocoles sécurisés comme TLS s'insèrent entre le transport et l'application (voir [[chiffrement]]). Les réseaux [[pair-a-pair]] reposent sur les mêmes couches, mais sans serveur central.
