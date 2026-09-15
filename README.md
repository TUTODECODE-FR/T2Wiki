# T2WIKI — Wiki pédagogique TUTODECODE

**T2WIKI** est le wiki pédagogique de l'association **TUTODECODE** (Association Loi 1901 à but non lucratif — SIREN 102763133, RNA W134011400). Il publie des fiches de connaissances en **informatique** et **cybersécurité**, rédigées et relues par la communauté.

- Site de l'association : https://tutodecode.org
- Organisation GitLab : https://gitlab.com/tutodecode-org
- Application compagnon : [T2DECODE](https://gitlab.com/tutodecode-org/T2DECODE) (application Flutter 100 % hors-ligne, d'où sont synchronisés les cours)

## Vision

T2WIKI rend le savoir TUTODECODE accessible dans un simple navigateur :

- **Des fiches pédagogiques** structurées (réseau, sécurité, système, cloud, cryptographie…), issues des cours de l'application T2DECODE et des contributions de la communauté.
- **Une gouvernance communautaire** : toute proposition de contenu passe par une **Merge Request** puis une **validation** par les mainteneurs avant publication.
- **Un écosystème cohérent** : le contenu de référence vit dans T2DECODE ; T2WIKI le synchronise automatiquement (voir [Synchronisation des cours](#synchronisation-des-cours)) et l'enrichit des contributions propres au wiki.

## Stack technique

- **Vue.js 3** (Composition API) + **Vue Router 4**
- **Vite** (build & dev server)
- Contenu des fiches en **Markdown** (dossier `content/fiches/`), rendu via `marked`
- Thème « Noir & Beige » TUTODECODE : fond `#000000`, accent `#F5EBDA`

## Démarrage rapide

```bash
npm install          # Installer les dépendances
npm run dev          # Serveur de développement (http://localhost:5173)
npm run build        # Build de production (dist/)
npm run preview      # Prévisualiser le build
npm run lint         # Vérifier le code (ESLint)
```

## Synchronisation des cours

Les fiches initiales sont extraites des cours embarqués dans l'application T2DECODE :

```bash
npm run sync:courses
```

Le script `scripts/sync-courses.sh` :

1. Clone (ou met à jour) le dépôt public [`tutodecode-org/T2DECODE`](https://gitlab.com/tutodecode-org/T2DECODE) en mode *shallow* dans un dossier temporaire.
2. Lit les cours depuis `assets/courses/courses_fr.json` (à défaut `assets/courses.json`).
3. Convertit chaque cours en une fiche Markdown avec *front matter* YAML dans `content/fiches/<id-du-cours>.md`, et génère l'index `content/fiches/index.json` utilisé par la vue liste.

Les fiches synchronisées peuvent ensuite être relues et amendées par MR comme tout autre contenu.

## Contribuer

Toute contribution (nouvelle fiche, correction, amélioration du site) passe par une **Merge Request** relue par les mainteneurs. Consultez [CONTRIBUTING.md](CONTRIBUTING.md) pour le workflow complet, les conventions de branches et l'obligation de signature **DCO** (`Signed-off-by`).

## Licences

- **Code source** : [GNU GPLv3](LICENSE) — cohérence avec l'écosystème TUTODECODE (T2DECODE).
- **Contenu pédagogique** (fiches, textes, cours) : [Creative Commons BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.fr).

---

© Association TUTODECODE — Fondé par Maxime MARTIN CIVET.
