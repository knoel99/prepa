# Journal — conversion PDF → Markdown, lot rapports (2026-10-05)

Suivi de l’issue [#92](https://github.com/knoel99/prepa/issues/92).
Hors production : écriture R2 uniquement. Pas de base catalogue, pas de Render, pas de front, aucun Markdown déjà présent réécrit, aucune clé supprimée.

Les fichiers ci-dessous ont été lus (texte natif du PDF, formules revues sur les pages) puis déposés seulement là où `*.md` était absent.

## Inventaire R2 avant le lot

Préfixes `annales/`, `copies/`, `programmes/` : 1046 objets.

| Situation | Nombre |
|---|---:|
| PDF et Markdown jumeaux | 381 |
| PDF sans Markdown | 222 |
| Markdown sans PDF | 62 |

PDF sans Markdown :

| Famille | Nombre |
|---|---:|
| Annales, sujets | 47 |
| Annales, rapports | 36 |
| Copies (clés plates `copies/<slug>.pdf`) | 139 |

Aucun Markdown de moins de 200 octets à côté d’un PDF. Les Markdown 2026 déjà en place (dont le travail de mise en forme #123) n’ont pas été ouverts en écriture. Aucun rapport 2026 orphelin : les huit annales 2026 sans Markdown sont des **sujets**.

## Lot envoyé

8 rapports courts (3 ou 4 pages), texte sélectionnable. Créés : 8. Déjà présents (skip) : 0. Échecs : 0.

| Clé créée | Octets |
|---|---:|
| `annales/x-ens/mp/physique/2015/rapport.md` | 6478 |
| `annales/x-ens/mp/physique/2013/rapport.md` | 6770 |
| `annales/x-ens/mp/physique/2016/rapport.md` | 8870 |
| `annales/x-ens/mp/physique/2011/rapport.md` | 7931 |
| `annales/x-ens/mp/physique/2012/rapport.md` | 6114 |
| `annales/x-ens/mp/maths-a/2012/rapport.md` | 9225 |
| `annales/x/mp/maths-b/2012/rapport.md` | 8343 |
| `annales/x/mp/maths-b/2013/rapport.md` | 6923 |

Les PDF jumeaux sont restés en place. Contrôle : `annales/x-ens/mp/maths-a/2025/rapport.md` inchangé (8828 octets).

## Reste après le lot

| Famille | PDF encore sans Markdown |
|---|---:|
| Annales, sujets | 47 |
| Annales, rapports | 28 |
| Copies plates | 139 |
| Total | 214 |

Prochains rapports, du plus court au plus long : `annales/x-ens/mp/physique/2017/rapport.pdf`, `annales/x-ens/mp/maths-a/2014/rapport.pdf`, `annales/x-ens/mp/maths-a/2013/rapport.pdf`, `annales/x-ens/mp/maths-a/2011/rapport.pdf`, puis le reste des rapports X / X-ENS 2010–2025 listés à l’inventaire (jusqu’à `annales/x-ens/mp/maths-a/2022/rapport.pdf`).

Les 139 copies sans Markdown sont pour l’essentiel des PDF 2026 (`copies/<slug>.pdf`). Elles ne sont pas des corrigés Markdown déjà polis : la clé `.md` n’existe pas. Elles n’ont pas été converties dans ce lot (priorité aux rapports d’annales).

## #141

Aucun rapport 2026 n’est apparu dans ce lot. Rien à rattacher aux fiches de ce côté.
