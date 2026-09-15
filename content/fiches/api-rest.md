---
id: "api-rest"
title: "APIs REST : Construire le Web Moderne"
description: "Comprends et construis des APIs REST professionnelles. JSON, HTTP verbs, authentification, rate limiting — de consommateur à créateur."
category: "web"
level: "beginner"
duration: "4h"
keywords:
  - "API"
  - "REST"
  - "HTTP"
  - "JSON"
  - "backend"
  - "web"
  - "CRUD"
  - "authentification"
source: "T2DECODE"
---


## Une API c'est Quoi ? La Métaphore du Serveur de Restaurant

# L'API, c'est le Serveur au Restaurant

Tu es client dans un restaurant (ton application). Tu ne vas pas en cuisine préparer ton repas toi-même (la base de données). À la place, tu appelles le **serveur** — l'API — qui prend ta commande, va en cuisine, et te rapporte exactement ce que tu as demandé.

```
Client (app mobile) → API REST → Base de données
 "Je veux la liste des cours" → SELECT * FROM courses
 ← [{id: 1, title: 'Linux'}, ...] ←
```

---

## Les 4 Verbes HTTP : CRUD

```
GET → Lire/Récupérer (R - Read)
POST → Créer (C - Create)
PUT → Remplacer (U - Update complet)
PATCH → Modifier partiel (U - Update partiel)
DELETE → Supprimer (D - Delete)

Exemples concrets sur une API de cours :

GET /api/cours → Liste tous les cours
GET /api/cours/42 → Détails du cours n°42
POST /api/cours → Créer un nouveau cours
PUT /api/cours/42 → Remplacer entièrement le cours 42
PATCH /api/cours/42 → Modifier seulement le titre du cours 42
DELETE /api/cours/42 → Supprimer le cours 42
```

---

## Codes HTTP : Le Langage des Statuts

```
2xx Succès
 200 OK → Réponse normale
 201 Created → Ressource créée avec succès
 204 No Content → Succès, rien à renvoyer (DELETE)

3xx ↪ Redirection
 301 Moved Permanently → L'URL a changé définitivement
 304 Not Modified → Utilise le cache

4xx Erreur CLIENT
 400 Bad Request → Ta requête est mal formée
 401 Unauthorized → Non authentifié (token manquant)
 403 Forbidden → Authentifié mais pas autorisé
 404 Not Found → Ressource introuvable
 429 Too Many Req → Rate limit dépassé

5xx Erreur SERVEUR
 500 Internal Server Error → Bug côté serveur
 502 Bad Gateway → Serveur intermédiaire défaillant
 503 Service Unavailable → Serveur surchargé ou en maintenance
```

---

## Structure d'une Réponse REST Professionnelle

```json
{
 "status": "success",
 "data": {
 "id": 42,
 "title": "Linux : Le Pouvoir du Terminal",
 "level": "beginner",
 "progress": 75
 },
 "meta": {
 "timestamp": "2024-01-15T14:32:00Z",
 "version": "v2",
 "requestId": "a1b2c3d4"
 }
}
```
