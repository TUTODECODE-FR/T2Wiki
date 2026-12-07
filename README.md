# T2Wiki — le wiki pédagogique de TUTODECODE

**Français** · [English](#english)

**T2Wiki** est le wiki de l'association **TUTODECODE** (association loi 1901, SIREN 102 763 133, RNA W134011896). Il explique chaque logiciel de l'association à la manière d'un article d'encyclopédie, référence tous les cours de l'application [T2DECODE](https://github.com/TUTODECODE-FR/T2DECODE) et relie entre elles des fiches de notions (réseau pair-à-pair, chiffrement, DNS, Linux…).

C'est un **site statique, 100 % hors ligne** : aucune ressource externe, aucun traceur, aucun serveur d'application. Il est publié sur le réseau pair-à-pair [T2C Phantom](https://github.com/TUTODECODE-FR/T2C-Phantom) et s'ouvre aussi directement depuis un disque ou une clé USB.

## Contenu

| Section | Source | Langues |
| --- | --- | --- |
| Logiciels (T2DECODE, TDC Studio, T2C Phantom, T2OS, T2Wiki) | `content/<langue>/logiciels/*.md`, avec infobox | FR, EN |
| Notions, reliées entre elles | `content/<langue>/notions/*.md` | FR, EN |
| Index des cours | généré depuis `data/courses/*.tdc` (catalogue T2DECODE) | FR, EN (cours rédigés en français) |
| Recherche | index JavaScript généré, sans serveur | FR, EN |

## Démarrage rapide

Python 3.9 ou plus récent, sans aucune dépendance.

```bash
python3 build.py                      # génère le site dans site/
python3 build.py --serve              # génère puis sert sur http://127.0.0.1:8000
python3 build.py --sync ../T2DECODE   # recopie le catalogue de cours depuis un clone de T2DECODE, puis génère
```

Le générateur échoue si un lien interne `[[...]]` est cassé : la CI GitLab et GitHub lance `python3 build.py` à chaque demande de fusion.

## Publier sur T2C Phantom

Le dossier `site/` se publie comme n'importe quel site `.t2c` : depuis un clone de T2C Phantom, le *seeder* compresse le dossier, le signe avec la clé Ed25519 de l'éditeur et prépare la capsule à envoyer sur le relais.

```bash
go run ./cmd/seeder --site-dir /chemin/vers/T2Wiki/site --key "$CLE_PRIVEE_BASE64"
```

La clé privée ne doit jamais être écrite dans ce dépôt.

## Arborescence

```
build.py                 générateur (bibliothèque standard Python)
content/fr|en/accueil.md page d'accueil
content/fr|en/logiciels/ articles logiciels
content/fr|en/notions/   articles notions
data/courses/            catalogue .tdc de T2DECODE
static/                  feuille de style, recherche, logos
site/                    sortie générée (non versionnée)
```

## Contribuer

Chaque proposition passe par une demande de fusion relue par les mainteneurs. Conventions, format des articles et signature DCO : voir [CONTRIBUTING.md](CONTRIBUTING.md).

## Licences

- **Code** (`build.py`, `static/`) : [GNU GPL v3](LICENSE).
- **Articles** (`content/`) : [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.fr).
- **Catalogue et fiches de cours** : extraits de T2DECODE, [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.fr).
- **Noms et logos** : réservés à l'association. Détails dans [LICENCE-CONTENU.md](LICENCE-CONTENU.md).

---

<a id="english"></a>
## English

**T2Wiki** is the learning wiki of the French non-profit **TUTODECODE**. It describes each piece of the association's software like an encyclopedia article, indexes every course of the [T2DECODE](https://github.com/TUTODECODE-FR/T2DECODE) app and links concept pages together. It is a fully offline static site, published on the [T2C Phantom](https://github.com/TUTODECODE-FR/T2C-Phantom) peer-to-peer network.

Build it with `python3 build.py` (Python 3.9+, no dependency); output goes to `site/`. Code under GNU GPL v3, articles under CC BY-SA 4.0, course excerpts under CC BY-NC-SA 4.0.

---

© Association TUTODECODE — fondée et présidée par Maxime MARTIN CIVET.
