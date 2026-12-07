---
title: T2C Phantom
summary: Encrypted peer-to-peer network engine of the TUTODECODE ecosystem, which shares learning modules and sites even without a central server.
logo: t2c-phantom.png
order: 3
status: Pre-release
keywords: p2p, réseau, chiffrement, dht, ed25519, dns
infobox:
  Developer: TUTODECODE association
  First release: 2026 (repository created on 27 May 2026)
  Latest release: 1.1.0
  Written in: Go
  Network library: libp2p
  Platforms: Linux, macOS, Windows
  Type: [[pair-a-pair|Peer-to-peer]] network
  License: Source-available, all rights reserved (client published for audit)
  Repository: [GitHub](https://github.com/TUTODECODE-FR/T2C-Phantom)
---
## Overview
**T2C Phantom** is the [[pair-a-pair|peer-to-peer]] network engine of the TUTODECODE ecosystem. Its motto: knowledge should not always depend on a centralised connection. It shares encrypted learning modules and sites, such as T2Wiki itself, between computers, including on a local network with no Internet access.

## Why a new network?
Proven networks already exist. IPFS is built for public storage, Tor for anonymity at the cost of speed. T2C Phantom aims at a specific trade-off: a light engine for unstable connections, which wraps its traffic in standard web streams (WSS on port 443) to stay reachable on filtered school networks.

## How it works
- **Decentralised directory**: peers are found through a distributed hash table (Kademlia DHT). `.t2c` names (for example `tutodecode.t2c`) are resolved locally with the `carnet.json` file, a bit like a serverless [[dns|DNS]].
- **Signed sites**: a site is compressed then [[signature-numerique|signed]] with its publisher's private key; the `.t2c` address is derived from the public key. Each peer checks the signature before serving the site.
- **Local network**: with mDNS and UDP broadcast, machines on the same network find each other and sync without Internet (see [[hors-ligne|offline-first]]).

## Cryptography
| Item | Technology | Role |
| --- | --- | --- |
| Transport | TLS 1.3 (WSS) | Traffic wrapping |
| Session | Noise protocol | Key exchange |
| Encryption | AES-256-GCM | Packet confidentiality |
| Identity | Ed25519 | Node signatures and authentication |
| Discovery | Kademlia DHT | Decentralised directory |

See also [[chiffrement|encryption]].

## Limits
T2C Phantom protects the content of exchanges, not anonymity: a machine's IP address stays visible to the relay it connects to. It does not replace Tor and does not protect an already compromised computer.

## Roadmap
- **1.2**: multiple relays with automatic failover, stealth mode.
- **1.3**: relay federation, peer reputation.
- **1.4**: community relays, bridge between local network and Internet.

## License
The client is published as source-available so anyone can audit it, but it is **not** [[logiciel-libre|free software]]: all rights reserved by the TUTODECODE association. The relay code is not published.

## Links
- [Client repository on GitHub](https://github.com/TUTODECODE-FR/T2C-Phantom)
- [Downloads on tutodecode.org](https://tutodecode.org/telecharger/)
