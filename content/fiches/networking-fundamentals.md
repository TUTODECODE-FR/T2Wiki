---
id: "networking-fundamentals"
title: "Réseaux : Du Câble à Internet en 1h"
description: "Comment fonctionne vraiment Internet ? IP, TCP, DNS, HTTP, TLS — décortique chaque protocole avec des analogies du monde réel."
category: "network"
level: "beginner"
duration: "4h"
keywords:
  - "réseau"
  - "TCP/IP"
  - "DNS"
  - "HTTP"
  - "protocoles"
  - "routage"
  - "subnet"
  - "OSI"
source: "T2DECODE"
---


## Le Modèle OSI : La Tour de Babel du Réseau

# La Lettre qui Traverse le Monde

Imagine que tu veuilles envoyer une lettre à quelqu'un en Australie. Ce n'est pas magique — ça suit un processus précis : tu écris (contenu), tu mets dans une enveloppe (emballage), tu indiques l'adresse (routage), La Poste prend le relais (transport), l'avion traverse les océans (physique).

Internet, c'est exactement pareil. Et le modèle OSI en est la carte.

---

## Les 7 Couches OSI (Mémo : PDN-TSAR)

```

 7. APPLICATION HTTP, FTP, DNS, SMTP, SSH 
 "L'app que l'utilisateur voit" 

 6. PRÉSENTATION Chiffrement TLS, compression 
 "Traduire et chiffrer" 

 5. SESSION Gestion des connexions 
 "Ouvrir et maintenir la conversation" 

 4. TRANSPORT TCP (fiable), UDP (rapide) 
 "Garantir la livraison des paquets" 

 3. RÉSEAU IP, routage, ICMP 
 "Trouver le chemin à travers l'internet" 

 2. LIAISON Ethernet, WiFi, MAC addresses 
 "Communiquer sur le réseau local" 

 1. PHYSIQUE Câbles, fibres, ondes radio 
 "Les bits voyagent sur du cuivre ou de la lumière"

```

**Quand tu ouvres YouTube :**
```
Ton navigateur demande la vidéo → Couche 7 (HTTP)
TLS chiffre la communication → Couche 6
TCP ouvre une connexion → Couche 4
Ta box trouve la route vers YouTube → Couche 3
Le WiFi transporte les paquets → Couche 2
Les ondes radio voyagent → Couche 1
```

---

## TCP vs UDP : Le Choix Fondamental

```
TCP (Transmission Control Protocol)
→ Fiable : chaque paquet est accusé de réception
→ Ordonné : les paquets arrivent dans l'ordre d'envoi
→ Lent : overhead du handshake + retransmissions
→ Usages : HTTP/HTTPS, emails, SSH, transfert de fichiers

UDP (User Datagram Protocol)
→ Non fiable : fire & forget, pas d'accusé de réception
→ Non ordonné : les paquets peuvent arriver dans n'importe quel ordre
→ Rapide : zéro overhead
→ Usages : streaming vidéo, jeux en ligne, DNS, VoIP

Analyse :
TCP = lettre recommandée avec accusé de réception
UDP = tract glissé sous la porte — peut-être lu, peut-être pas
```

---

## Le 3-Way Handshake TCP

```
Client Serveur

 SYN "Je veux me connecter"

 SYN-ACK "OK, je suis prêt"

 ACK "Parfait, on peut parler"

 [ DONNÉES ] 

```

Avant chaque connexion TCP (HTTP, SSH, SMTP...), ce dialogue de 3 messages s'effectue. C'est pour ça que la latence compte : un aller-retour supplémentaire avant même de transférer quoi que ce soit.
