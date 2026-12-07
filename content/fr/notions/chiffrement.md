---
title: Chiffrement
summary: Transformation d'un message pour que seules les personnes qui ont la bonne clé puissent le lire.
keywords: cryptographie, chiffrement, aes, rsa, tls, clés
---
## Définition
**Chiffrer** un message, c'est le rendre illisible pour qui ne possède pas la **clé** de déchiffrement. Le chiffrement protège la **confidentialité** ; il ne garantit pas à lui seul l'authenticité, rôle de la [[signature-numerique|signature numérique]].

## Symétrique et asymétrique
| Type | Principe | Exemples |
| --- | --- | --- |
| Symétrique | La même clé chiffre et déchiffre. Rapide. | AES, ChaCha20 |
| Asymétrique | Une clé publique chiffre, une clé privée déchiffre. Permet d'échanger des secrets sans se rencontrer. | RSA, courbes elliptiques |

En pratique, on combine les deux : une méthode asymétrique sert à se mettre d'accord sur une clé, puis un chiffrement symétrique protège les données. C'est ce que fait TLS, le protocole du cadenas HTTPS.

## Chiffrement authentifié
Les modes modernes comme **AES-GCM** chiffrent et vérifient en même temps que le message n'a pas été modifié.

## Dans l'écosystème TUTODECODE
[[logiciel:t2c-phantom]] chiffre ses échanges de bout en bout avec le protocole Noise et AES-256-GCM, à l'intérieur d'une connexion TLS 1.3. [[logiciel:t2decode]] contient un module qui montre AES, RSA et le hachage pas à pas.

Voir aussi : [[modele-tcp-ip]], [[pair-a-pair]].
