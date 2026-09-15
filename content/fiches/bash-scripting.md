---
id: "bash-scripting"
title: "Bash : Automatise Tout, Ne Fais Plus Rien"
description: "Scripts puissants pour automatiser tes tâches répétitives. Boucles, conditions, fonctions, cron jobs — deviens le maître du shell."
category: "linux"
level: "intermediate"
duration: "4h30"
keywords:
  - "bash"
  - "scripting"
  - "automatisation"
  - "cron"
  - "shell"
  - "devops"
source: "T2DECODE"
---


## Ton Premier Script qui Fait Quelque Chose d'Utile

# La Nuit Où un Script m'a Économisé 4 Heures

Chaque lundi matin, même rituel : copier 47 fichiers de logs depuis 3 serveurs, les renommer avec la date, les compresser, et les envoyer par email à mon chef.

**45 minutes de travail manuel. Chaque semaine. Pendant 8 mois.**

Un soir, épuisé, j'ai passé 2 heures à écrire un script Bash. Maintenant ça tourne tout seul à 7h du matin via cron. Mon chef reçoit ses logs. Moi, je dors.

> **Le temps d'automatiser quelque chose est toujours rentabilisé.**

---

## Anatomie d'un Script Bash Solide

```bash
#!/bin/bash
# ↑ Le Shebang : dit au système quel interpréteur utiliser
# Toujours la première ligne. Toujours.

# ============================================================
# Nom : backup_logs.sh
# Auteur : Alice Martin
# Date : 2024-01-15
# Usage : ./backup_logs.sh [--dry-run]
# ============================================================

# === CONFIGURATION (facile à modifier) ===
SOURCE_DIR="/var/log/nginx"
DEST_DIR="/backup/logs"
RETENTION_JOURS=30
DATE=$(date +%Y-%m-%d) # Format : 2024-01-15

# === MODE STRICT (détecte les erreurs) ===
set -euo pipefail
# -e : stoppe si une commande échoue
# -u : erreur si variable non définie
# -o pipefail : erreur si une commande dans un pipe échoue

# === FONCTIONS ===
log() { echo "[$(date '+%H:%M:%S')] $*"; }
error() { echo " ERREUR: $*" >&2; exit 1; }

# === VÉRIFICATIONS ===
[[ -d "$SOURCE_DIR" ]] || error "Dossier source inexistant : $SOURCE_DIR"
[[ -d "$DEST_DIR" ]] || mkdir -p "$DEST_DIR"

# === LOGIQUE PRINCIPALE ===
log "Démarrage backup logs..."

# Copie et compression
tar -czf "$DEST_DIR/logs-$DATE.tar.gz" -C "$SOURCE_DIR" .
log "Archive créée : logs-$DATE.tar.gz"

# Nettoyage des vieux backups
find "$DEST_DIR" -name "*.tar.gz" -mtime +$RETENTION_JOURS -delete
log "Nettoyage : backups de plus de $RETENTION_JOURS jours supprimés"

log " Backup terminé avec succès"
```

---

## Variables : Les Règles d'Or

```bash
# Déclaration (pas d'espaces autour du =)
NOM="Alice" # Correct
NOM = "Alice" # Erreur de syntaxe !

# Utilisation : toujours entre guillemets
echo "Bonjour $NOM" # Simple
echo "Fichier : ${NOM}_config" # Avec texte collé : utiliser {}

# Variables spéciales indispensables
echo $0 # Nom du script
echo $1 # Premier argument
echo $# # Nombre d'arguments
echo $? # Code retour de la dernière commande (0=succès)
echo $$ # PID du script courant
echo $@ # Tous les arguments

# Sous-shell : capturer la sortie d'une commande
DATE=$(date +%Y-%m-%d) # Méthode moderne 
DATE=`date +%Y-%m-%d` # Ancienne méthode (à éviter)

NB_FICHIERS=$(ls /etc | wc -l)
echo "Il y a $NB_FICHIERS fichiers dans /etc"
```


## Cron Jobs : Programmer le Futur

# ⏰ Cron : Le Planificateur Silencieux

Cron est l'outil qui fait tourner Internet pendant que tout le monde dort. Sauvegardes nocturnes, rapports hebdomadaires, nettoyages automatiques — tout ça, c'est du cron.

---

## Syntaxe Cron : 5 Champs, Puissance Infinie

```
 Minute (0-59)
 Heure (0-23)
 Jour mois (1-31)
 Mois (1-12)
 Jour semaine (0-7, 0 et 7 = dimanche)

* * * * * commande

Exemples :
0 2 * * * → Tous les jours à 2h00
*/15 * * * * → Toutes les 15 minutes
0 9 * * 1 → Chaque lundi à 9h00
0 0 1 * * → Le 1er de chaque mois à minuit
30 18 * * 1-5 → Lundi-vendredi à 18h30
@reboot → Au démarrage du système
@daily → Équivalent à '0 0 * * *'
```

---

## Éditer et Gérer les Cron Jobs

```bash
crontab -e # Éditer votre crontab
crontab -l # Lister vos cron jobs
crontab -r # Supprimer TOUT (attention !)

# Logs des exécutions cron :
tail -f /var/log/syslog | grep CRON

# Exemple de crontab complète :
# Backup quotidien à 3h du matin
0 3 * * * /home/alice/scripts/backup.sh >> /var/log/backup.log 2>&1

# Nettoyage hebdomadaire le dimanche à minuit
0 0 * * 0 find /tmp -mtime +7 -delete

# Rapport de santé toutes les heures
0 * * * * /home/alice/scripts/health_check.sh | mail -s "Santé Serveur" admin@tutodecode.fr
```
