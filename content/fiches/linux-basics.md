---
id: "linux-basics"
title: "Linux : Le Pouvoir du Terminal"
description: "Maîtrisez le système qui fait tourner 96% des serveurs mondiaux. Du premier pwd au scripting avancé."
category: "linux"
level: "beginner"
duration: "6h"
keywords:
  - "linux"
  - "terminal"
  - "bash"
  - "commandes"
  - "sysadmin"
source: "T2DECODE"
---


## Architecture et Commandes Essentielles

# 🚨 Incident de Prod #01 : Diagnostic d'Urgence à 3h du Matin

> **Mise en situation réelle :** Il est 3h14 du matin. Votre téléphone sonne : le serveur principal d'hébergement API ne répond plus. Vous ouvrez votre terminal, vous vous connectez en SSH (`ssh admin@192.168.1.50`). Pas d'interface graphique, aucun bouton, aucun mulot. Seul un écran noir et un curseur qui clignote.
>
> Vous avez **60 secondes** pour auditer la machine, comprendre qui vous êtes, où vous êtes dans le système, et identifier si le serveur est victime d'une surcharge mémoire ou d'une attaque DDoS.

---

## 🧠 1. Les Deux Mondes : Kernel Space vs User Space

Pour administrer Linux comme un professionnel, vous devez comprendre ce qui se passe sous le capot :

- **Le Noyau Linux (Kernel Space) :** C'est le cœur absolu du système d'exploitation. Il gère l'accès direct au processeur (CPU), à la mémoire RAM et aux disques durs. Aucun logiciel utilisateur ne peut toucher directement au matériel sans passer par le noyau via des **System Calls** (appels système).
- **L'Espace Utilisateur (User Space) :** C'est là où s'exécutent vos logiciels, vos serveurs web (Nginx), vos bases de données (PostgreSQL) et votre terminal (Bash). Si un logiciel plante dans l'espace utilisateur, le système reste stable.

---

## ⚡ 2. Le Kit de 7 Commandes Réflexes d'Audit Système

Lorsque vous prenez en main une machine inconnue, tapez ces 7 commandes dans l'ordre exact :

```bash
whoami       # 1. Quel utilisateur suis-je ? (admin, www-data, ou root ?)
pwd          # 2. Dans quel dossier suis-je positionné (Print Working Directory) ?
hostname     # 3. Quel est le nom réseau officiel de cette machine ?
uname -a     # 4. Quelle est la version exacte du noyau Linux et de l'architecture (x86_64, arm64) ?
uptime       # 5. Depuis combien de temps la machine tourne-t-elle et quelle est sa charge CPU ?
free -h      # 6. Combien de RAM est disponible et la mémoire SWAP est-elle saturée ?
df -h        # 7. Reste-t-il de l'espace libre sur les partitions disques ?
```

### 📊 Décryptage de la commande `uptime` :

Lorsque vous tapez `uptime`, vous obtenez un résultat de ce type :
```
 03:15:42 up 142 days, 12:04,  2 users,  load average: 4.12, 2.85, 1.10
```
- `142 days` : Le serveur fonctionne sans redémarrer depuis 142 jours (la force de Linux !).
- `load average: 4.12, 2.85, 1.10` : C'est la charge moyenne du processeur sur **1 minute**, **5 minutes** et **15 minutes**.
- 💡 **La Règle d'Or de la Charge CPU :** Si votre processeur possède **4 cœurs** et que le load average dépasse **4.0**, votre serveur est saturé et des processus attendent en file d'attente !

---

## 📂 3. La Carte de l'Arborescence FHS (Filesystem Hierarchy Standard)

Sous Windows, chaque disque a sa lettre (`C:\`, `D:\`). Sous Linux, **tout commence à la racine `/`** :

| Répertoire | Rôle & Contenu | Niveau de Sécurité |
| :--- | :--- | :--- |
| `/etc` | Tous les fichiers de configuration du système (Nginx, SSH, utilisateurs) | ⚠️ Fichiers critiques (Root) |
| `/var` | Données variables : logs (`/var/log`), bases de données (`/var/lib/mysql`) | 📈 Surveiller la taille |
| `/home` | Répertoires personnels des utilisateurs standards | 👤 Espace utilisateur |
| `/proc` | Pseudo-système de fichiers virtuel reflétant l'état du noyau et des processus | 🧠 Directement en RAM |
| `/bin` & `/usr/bin` | Exécutables et commandes système (`ls`, `grep`, `python3`) | 🔒 Protégé en écriture |

---

## 🔐 4. La Règle d'Or UNIX : Tout est Fichier

Sous Linux, il n'y a pas de base de registre centrale comme sous Windows. **Chaque composant du système est représenté par un simple fichier texte :**

- Vos interfaces réseau ? Fichiers dans `/sys/class/net/`
- Vos périphériques matériels ? Fichiers spéciaux dans `/dev/` (ex: `/dev/sda` pour le premier disque dur)
- Les informations sur le processeur ? Le fichier `/proc/cpuinfo`

```
🎯 RÈGLE DE TERRAIN : Si vous savez lire, filtrer et modifier un fichier texte avec un éditeur, vous savez administrer 100% des serveurs Linux de la planète !
```

---

## ⚠️ 5. Le Piège Classique en Entretien Technique & Certification

> **Question d'Examen LPIC / Recruteur :**
> *"Pourquoi est-il fortement déconseillé de travailler constamment en tant qu'utilisateur `root` ?"*
>
> ❌ **Mauvaise Réponse :** *"Parce que root est trop compliqué à utiliser."*
>
> ✅ **La Réponse d'Ingénieur :** L'utilisateur `root` possède les privilèges absolus sur le système et Outrepasse toutes les protections des fichiers. Une erreur de frappe comme `rm -rf / tmp/demo` (avec un espace accidentel après `/`) détruira l'intégralité du système d'exploitation sans demander aucune confirmation. La bonne pratique industrielle consiste à utiliser un compte standard avec la commande `sudo` pour les actions administratives ciblées.


## Naviguer comme un Ninja du Terminal

# L'Art de la Navigation Sans GPS

Imaginez le système de fichiers Linux comme une ville. La racine `/` est la mairie — le centre absolu. Chaque quartier (`/home`, `/etc`, `/var`) a une fonction précise. Et vous, vous êtes le coursier qui doit s'y retrouver sans jamais sortir de carte.

La bonne nouvelle ? Contrairement à une ville, Linux est **parfaitement logique**. Une fois que vous comprenez la structure, vous ne serez plus jamais perdu.

---

## L'Arborescence Linux : La Carte Mentale Essentielle

```
/ ← Racine (Root). Point de départ absolu.

 home/ ← Les maisons des utilisateurs
 alice/ ← Votre espace. Vous y avez tous les droits.
 Documents/
 Téléchargements/
 .ssh/ ← Fichier caché (commence par .) = vos clés SSH
 bob/

 etc/ ← Editable Text Config : toutes les configs système
 nginx/ ← Config du serveur web
 ssh/ ← Config SSH
 crontab ← Tâches planifiées

 var/ ← Variable data : ce qui change constamment
 log/ ← Tous les logs système (votre boîte noire)
 www/ ← Fichiers de sites web

 usr/ ← User System Resources : logiciels installés
 bin/ ← Les exécutables de vos programmes

 tmp/ ← Temporaire : se vide à chaque redémarrage
 bin/ ← Binaires essentiels (ls, cat, mkdir...)
 root/ ← Home du super-utilisateur root (≠ /)
```

---

## Les Chemins Absolus vs Relatifs

C'est LA distinction fondamentale que tout débutant doit maîtriser :

```
Chemin ABSOLU → Commence par / → Valide depuis n'importe où
Chemin RELATIF → Commence sans / → Relatif à votre position actuelle

Exemple :
Vous êtes dans /home/alice

/home/alice/Documents/rapport.txt ← ABSOLU (toujours valide)
Documents/rapport.txt ← RELATIF (valide seulement depuis /home/alice)
./Documents/rapport.txt ← RELATIF avec ./ (même chose, explicite)
../bob/fichier.txt ← RELATIF avec ../ (remonte d'un niveau)
```

**Règle pro :** Dans les scripts, utilisez TOUJOURS les chemins absolus. Jamais de surprise selon d'où le script est lancé.
