---
id: "javascript-modern"
title: "JavaScript Moderne : Maîtriser le Web"
description: "Le seul langage du navigateur. ES6+, async/await, et les patterns qui font la différence entre junior et senior."
category: "javascript"
level: "intermediate"
duration: "5h"
keywords:
  - "javascript"
  - "es6"
  - "async"
  - "web"
  - "frontend"
source: "T2DECODE"
---


## Asynchronisme et Écosystème Web

# Asynchronisme et Écosystème Web

JavaScript (ECMAScript) est le moteur exécutif exclusif des navigateurs web et un acteur majeur du backend (Node.js, Deno). La norme ES6 (2015) et ses itérations successives ont profondément modernisé le langage, introduisant des structures de données fortes et des paradigmes de gestion asynchrone robustes.

---

## L'Event Loop et le Modèle Non-Bloquant

JavaScript est fondamentalement **mono-thread** (single-threaded). La concurrence est gérée via une Event Loop asynchrone non-bloquante.

1. **Call Stack** : Empilement des frames d'exécution synchrones.
2. **Web APIs / Libuv** : Délégation des opérations I/O (réseau, timers, système de fichiers).
3. **Task Queue & Microtask Queue** : File d'attente des callbacks résolus (les Promesses ayant priorité via les microtasks).

Lorsqu'une requête réseau est initiée, le thread principal n'est jamais bloqué. L'Event Loop réinjectera la callback dans la Call Stack uniquement lorsque celle-ci sera vide.

---

## ES6+ : Modernisation du Langage

L'usage de `var` est obsolète en raison de son scope fonctionnel imprévisible (hoisting). L'ingénierie moderne impose :
- `const` : Référence immuable (par défaut).
- `let` : Variable à scope de bloc (uniquement en cas de mutation justifiée).

La gestion asynchrone est passée des callbacks imbriquées aux Promises, puis à la syntaxe `async/await`, permettant une lecture quasi-synchrone du flux d'opérations tout en maintenant les performances I/O.
