---
title: Digital signature
summary: Mathematical proof that a file really comes from its author and was not modified.
keywords: signature, ed25519, hachage, sha-256, intégrité
---
## Definition
A **digital signature** is computed from a file and a **private key**. Anyone can check it with the matching **public key**. If a single byte of the file changes, the check fails.

## Hashing
Before signing, the file's **fingerprint** (or *hash*) is often computed with a function such as SHA-256. This fixed-size fingerprint changes completely at the slightest change in the file. Comparing a download's hash with the one published by its publisher already checks its integrity.

## Ed25519
**Ed25519** is an elliptic-curve signature algorithm: fast, with short keys (32 bytes), and hard to misuse. It is widespread in modern tools, from SSH to [[pair-a-pair|peer-to-peer]] networks.

## In the TUTODECODE ecosystem
- [[logiciel:tdc-studio]] signs [[format-tdc|.tdc]] courses with Ed25519.
- [[logiciel:t2c-phantom]] signs every published site: the `.t2c` address is derived from the publisher's public key, and each peer checks the signature before serving the site.
- [[logiciel:t2decode]] checks the SHA-256 hashes of its own files at startup.

See also: [[chiffrement|encryption]].
