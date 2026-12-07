---
title: T2C Phantom
summary: Moteur réseau pair-à-pair chiffré de l'écosystème TUTODECODE, qui distribue modules et sites éducatifs même sans serveur central.
logo: t2c-phantom.png
order: 3
status: Pré-version
keywords: p2p, réseau, chiffrement, dht, ed25519, dns
infobox:
  Développeur: Association TUTODECODE
  Première version: 2026 (dépôt créé le 27 mai 2026)
  Dernière version: 1.1.0
  Écrit en: Go
  Bibliothèque réseau: libp2p
  Plateformes: Linux, macOS, Windows
  Type: [[pair-a-pair|Réseau pair-à-pair]]
  Licence: Source disponible, tous droits réservés (client publié pour audit)
  Dépôt: [GitHub](https://github.com/TUTODECODE-FR/T2C-Phantom)
---
## Présentation
**T2C Phantom** est le moteur réseau [[pair-a-pair|pair-à-pair]] de l'écosystème TUTODECODE. Sa devise : « le savoir ne devrait pas toujours dépendre d'une connexion centralisée ». Il sert à distribuer des modules éducatifs chiffrés et des sites, comme T2Wiki lui-même, entre ordinateurs, y compris sur un réseau local sans accès à Internet.

## Pourquoi un nouveau réseau ?
Des réseaux éprouvés existent déjà. IPFS est pensé pour le stockage public, Tor pour l'anonymat au prix de la vitesse. T2C Phantom vise un compromis précis : un moteur léger, prévu pour les connexions instables, qui encapsule son trafic dans des flux web standards (WSS sur le port 443) pour rester disponible dans les réseaux d'établissement filtrés.

## Fonctionnement
- **Annuaire décentralisé** : la découverte des pairs repose sur une table de hachage distribuée (Kademlia DHT). Les noms en `.t2c` (par exemple `tutodecode.t2c`) sont résolus localement grâce au fichier `carnet.json`, un peu comme un [[dns|DNS]] sans serveur.
- **Sites signés** : un site est compressé puis [[signature-numerique|signé]] avec la clé privée de son éditeur ; l'adresse `.t2c` est dérivée de sa clé publique. Chaque pair vérifie la signature avant de servir le site.
- **Réseau local** : grâce à mDNS et à la diffusion UDP, des machines sur le même réseau se découvrent et se synchronisent sans Internet (voir [[hors-ligne]]).

## Cryptographie
| Élément | Technologie | Rôle |
| --- | --- | --- |
| Transport | TLS 1.3 (WSS) | Encapsulation du trafic |
| Session | Protocole Noise | Négociation des clés |
| Chiffrement | AES-256-GCM | Confidentialité des paquets |
| Identité | Ed25519 | Signatures et authentification des nœuds |
| Découverte | Kademlia DHT | Annuaire décentralisé |

Voir aussi [[chiffrement]].

## Limites
T2C Phantom protège le contenu des échanges, pas l'anonymat : l'adresse IP d'une machine reste visible du relais auquel elle se connecte. Il ne remplace pas Tor et ne protège pas un ordinateur déjà compromis.

## Feuille de route
- **1.2** : plusieurs relais avec bascule automatique, mode discret.
- **1.3** : fédération de relais, réputation des pairs.
- **1.4** : relais communautaires, pont entre réseau local et Internet.

## Licence
Le client est publié en « source disponible » pour que chacun puisse l'auditer, mais ce n'est **pas** un [[logiciel-libre|logiciel libre]] : tous droits réservés à l'association TUTODECODE. Le code des relais n'est pas publié.

## Liens
- [Dépôt du client sur GitHub](https://github.com/TUTODECODE-FR/T2C-Phantom)
- [Téléchargements sur tutodecode.org](https://tutodecode.org/telecharger/)
