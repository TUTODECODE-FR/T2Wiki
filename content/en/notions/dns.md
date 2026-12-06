---
title: DNS
summary: Directory that translates human-readable domain names into the IP addresses machines use.
keywords: dns, résolution, zone, enregistrement
---
## Definition
The **DNS** (*Domain Name System*) maps a name such as `tutodecode.org` to an IP address. It is a database spread across the world and organised as a tree: the root, then top-level domains (`.org`, `.fr`), then domains.

## Resolution
When you type a name, the computer asks a **resolver**, which walks down the tree to the server that is authoritative for that name. The answer is cached for a period called the TTL. DNS uses port 53, over UDP for most queries and TCP for large answers.

## Common records
| Type | Role |
| --- | --- |
| A / AAAA | IPv4 / IPv6 address |
| CNAME | Alias to another name |
| MX | Mail server |
| TXT | Free text (verifications, policies) |

## A serverless DNS
On the [[logiciel:t2c-phantom]] network, `.t2c` names do not go through the Internet DNS: they are resolved locally with a `carnet.json` file and the [[pair-a-pair|peer-to-peer]] directory.

See also: [[modele-tcp-ip]].
