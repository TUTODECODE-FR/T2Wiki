---
title: TCP/IP model
summary: Layered breakdown of the protocols that run the Internet and local networks.
keywords: réseau, tcp/ip, osi, protocoles, routage
---
## Definition
The **TCP/IP model** describes how data travels from one machine to another by going through **layers**, each with its own role. The more theoretical **OSI model** has seven.

## The layers
| TCP/IP layer | Role | Examples |
| --- | --- | --- |
| Application | What the user works with | HTTP, [[dns|DNS]], SSH |
| Transport | Delivery between two programs | TCP (reliable), UDP (fast) |
| Internet | Delivery between two machines, across routers | IPv4, IPv6 |
| Network access | Transmission over the physical medium | Ethernet, Wi-Fi |

Each layer adds its own header to the data: this is **encapsulation**.

## Going further
Secure protocols such as TLS sit between transport and application (see [[chiffrement|encryption]]). [[pair-a-pair|Peer-to-peer]] networks rely on the same layers, without a central server.
