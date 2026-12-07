---
title: Peer-to-peer network
summary: Network layout where each machine is both client and server, with no mandatory central point.
keywords: p2p, dht, libp2p, réseau
---
## Definition
In a **peer-to-peer** network (P2P), each computer, called a **peer**, can both request and provide data. It differs from the **client-server** model, where every client talks to a central server.

## How peers find each other
Without a central server, there must be a way to know who holds what. The most common answer is the **distributed hash table** (DHT): each peer keeps a small part of the directory, and a lookup hops from peer to peer until it reaches the answer. Kademlia is the most widely used DHT algorithm; it measures the "distance" between two identifiers with an exclusive OR.

On a local network, peers can also discover each other by broadcast (mDNS, UDP), without any Internet access.

## Strengths and limits
- **Resilience**: one machine going down does not stop the network.
- **Offline**: a local network is enough (see [[hors-ligne|offline-first]]).
- **Trust**: anyone can join, hence the need for [[chiffrement|encryption]] and [[signature-numerique|signatures]] to check what you receive.

## In the TUTODECODE ecosystem
[[logiciel:t2c-phantom]] is a peer-to-peer network built on libp2p and Kademlia. It shares [[logiciel:t2decode]] courses and sites such as [[logiciel:t2wiki]].

See also: [[modele-tcp-ip]], [[dns]].
