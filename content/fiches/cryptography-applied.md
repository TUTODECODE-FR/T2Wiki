---
id: "cryptography-applied"
title: "Cryptographie Pratique : Chiffre, Signe, Protège"
description: "AES, RSA, hachage, signatures numériques, TLS — comprends les outils qui protègent les données de milliards d'utilisateurs. Sans maths incompréhensibles."
category: "security"
level: "intermediate"
duration: "4h"
keywords:
  - "cryptographie"
  - "AES"
  - "RSA"
  - "hachage"
  - "chiffrement"
  - "TLS"
  - "clés"
  - "HMAC"
source: "T2DECODE"
---


## Hachage vs Chiffrement : Deux Armes Différentes

# Le Malentendu Qui Coûte des Millions

En 2012, LinkedIn se fait hacker. **117 millions** de mots de passe volés. La catastrophe ? LinkedIn avait haché les mots de passe en SHA-1 sans sel. En quelques heures, des milliards de hachages SHA-1 pré-calculés (rainbow tables) permettent de retrouver 90% des mots de passe en clair.

La confusion entre hachage et chiffrement, et les mauvais algorithmes, sont des erreurs classiques aux conséquences dramatiques.

---

## Hachage : Une Rue à Sens Unique

```
Fonction de hachage = moulin à café

Grains de café (données) → [MOULIN] → Café moulu (hash)

 Irréversible : impossible de reconstituer les grains depuis le café
 Déterministe : mêmes grains → même café, toujours
 Sensible : 1 grain différent → café totalement différent (avalanche)

Usages :
→ Stocker les mots de passe (ne jamais stocker en clair)
→ Vérifier l'intégrité d'un fichier (checksum)
→ Signatures numériques
→ Blockchain (chaque bloc contient le hash du précédent)
```

```python
import hashlib

# SHA-256 : l'algorithme standard
hash1 = hashlib.sha256(b'tutodecode').hexdigest()
hash2 = hashlib.sha256(b'tutodecod').hexdigest() # 1 char différent !

print(hash1) # 2c3f5e8a... (64 caractères hex)
print(hash2) # a9f1c2b7... complètement différent !
# C'est l'effet avalanche : moindre changement = hash totalement différent.
```

---

## Chiffrement : Aller-Retour Possible

```
Chiffrement symétrique (AES)
→ Même clé pour chiffrer ET déchiffrer
→ Rapide, efficace pour grandes données
→ Problème : comment partager la clé sans qu'elle soit interceptée ?

Chiffrement asymétrique (RSA)
→ 2 clés : Publique (chiffre) et Privée (déchiffre)
→ Je publie ma clé publique. Tout le monde peut m'envoyer un message chiffré.
→ Seule ma clé privée peut déchiffrer. Je suis le seul à lire.
→ Plus lent, limité à petites données (utilisé pour chiffrer la clé AES)

TLS en pratique :
1. RSA échange une clé AES secrète (asymétrique = lent mais sécurisé)
2. AES chiffre tout le reste de la conversation (symétrique = rapide)
```

---

## Mots de Passe : Ne Jamais Utiliser SHA-256 Brut

```
SHA-256 → 1 milliard de hachages/seconde sur GPU. Cassé en minutes.
bcrypt → 100 hachages/seconde. Résistant par design.
Argon2id → Le standard moderne. Résistant aux GPU ET aux ASIC.

Règle d'or : SHA-256 = intégrité de fichiers.
 bcrypt/Argon2 = mots de passe.
 Ne jamais confondre les deux.
```
