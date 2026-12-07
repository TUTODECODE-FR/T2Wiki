---
title: Encryption
summary: Transforming a message so that only people holding the right key can read it.
keywords: cryptographie, chiffrement, aes, rsa, tls, clés
---
## Definition
**Encrypting** a message makes it unreadable to anyone without the decryption **key**. Encryption protects **confidentiality**; on its own it does not prove authenticity, which is the job of a [[signature-numerique|digital signature]].

## Symmetric and asymmetric
| Type | Principle | Examples |
| --- | --- | --- |
| Symmetric | The same key encrypts and decrypts. Fast. | AES, ChaCha20 |
| Asymmetric | A public key encrypts, a private key decrypts. Lets people share secrets without meeting. | RSA, elliptic curves |

In practice both are combined: an asymmetric method agrees on a key, then symmetric encryption protects the data. That is what TLS, the protocol behind the HTTPS padlock, does.

## Authenticated encryption
Modern modes such as **AES-GCM** encrypt and check at the same time that the message was not tampered with.

## In the TUTODECODE ecosystem
[[logiciel:t2c-phantom]] encrypts its exchanges end to end with the Noise protocol and AES-256-GCM, inside a TLS 1.3 connection. [[logiciel:t2decode]] has a module showing AES, RSA and hashing step by step.

See also: [[modele-tcp-ip]], [[pair-a-pair]].
