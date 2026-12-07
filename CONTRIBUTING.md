# Contribuer à T2WIKI

Merci de contribuer au wiki pédagogique TUTODECODE ! Ce document décrit le workflow de contribution.

## Principe général

**Toute modification passe par une Merge Request (MR) relue et validée par un mainteneur.** Aucune contribution n'est poussée directement sur `main`.

## Workflow

1. **Forkez** le dépôt (ou créez une branche si vous êtes membre de l'organisation).
2. **Créez une branche** depuis `main` avec un préfixe explicite :
   - `fiche/<sujet>` — nouvelle fiche ou refonte de contenu (ex. `fiche/vlan-basics`)
   - `fix/<sujet>` — correction de contenu ou de bug (ex. `fix/typo-fiche-dns`)
   - `feat/<sujet>` — évolution du site (ex. `feat/recherche-fiches`)
   - `chore/<sujet>` — maintenance, dépendances, CI
3. **Commitez** vos changements (voir [Signature DCO](#signature-dco-obligatoire)).
4. **Ouvrez une Merge Request** vers `main` en utilisant le [template par défaut](.gitlab/merge_request_templates/default.md). Décrivez le *quoi* et le *pourquoi*, liez l'issue concernée (`Closes #123`).
5. **Vérifiez la CI** : les jobs `lint` et `build` doivent être verts.
6. **Revue** : un mainteneur relit le contenu (exactitude pédagogique, ton, sources) et le code le cas échéant. Répondez aux commentaires en poussant des commits supplémentaires sur la même branche.
7. **Merge** : effectué par un mainteneur après validation (squash si l'historique est bruité).

## Signature DCO (obligatoire)

T2WIKI applique le [Developer Certificate of Origin](https://developercertificate.org/). **Chaque commit doit contenir un trailer `Signed-off-by` avec votre identité réelle** :

```
Signed-off-by: Prénom NOM <prenom.nom@example.org>
```

Ajoutez-le automatiquement avec :

```bash
git commit -s
```

En signant, vous certifiez que vous avez le droit de soumettre cette contribution sous les licences du projet (GPLv3 pour le code, CC BY-SA 4.0 pour le contenu).

> **Contributeurs humains uniquement.** Les commits doivent porter **uniquement** le `Signed-off-by:` du contributeur humain. Aucun trailer `Co-authored-by:` pour un outil d'IA (Cursor, Claude, Copilot, etc.) n'est accepté, conformément à la règle en vigueur dans l'écosystème TUTODECODE. L'assistance par IA est tolérée pendant le développement, mais n'est **jamais créditée** dans un commit : le contributeur humain assume l'entière responsabilité du contenu.

## Contenu des articles

- Langues : **français** et **anglais**. Un article existe dans `content/fr/` et `content/en/` sous le même nom de fichier.
- Logiciels : `content/<langue>/logiciels/<id>.md`, avec une `infobox` dans l'en-tête. Notions : `content/<langue>/notions/<id>.md`.
- Liens internes : `[[notion]]`, `[[notion|texte]]`, `[[logiciel:id]]`, `[[cours:id]]`. Le générateur échoue sur un lien cassé.
- Les `keywords` de l'en-tête relient automatiquement un article aux notions et aux cours qui partagent un mot-clé.
- L'index des cours ne s'écrit pas à la main : il est généré depuis `data/courses/*.tdc` (copie du catalogue T2DECODE, `python3 build.py --sync ../T2DECODE`).
- Structure recommandée : mise en situation ou définition → notions clés → exemples concrets → pièges courants → pour aller plus loin.
- Pas de contenu copié-collé depuis des sources protégées ; citez vos sources.
- Vocabulaire pédagogique : on écrit pour des débutants curieux autant que pour des techniciens.

## Code

- Générateur : Python 3, bibliothèque standard uniquement (`build.py`). Le site produit n'utilise aucune ressource externe.
- Thème « Noir & Beige » : fond `#000000`, texte/accent `#F5EBDA`. Pas de couleurs vives hors accents validés.
- `python3 build.py` doit passer avant toute demande de fusion.

## Signaler un problème ou proposer une idée

Ouvrez une **issue** avec le template adapté ([Tâche](.gitlab/issue_templates/task.md) ou [Bug](.gitlab/issue_templates/bug.md)).

## Questions

Contactez les mainteneurs via les issues GitLab ou https://tutodecode.org.
