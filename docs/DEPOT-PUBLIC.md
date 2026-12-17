# Dépôt public des corrigés (`knoel99/corriges-concours`)

Depuis le 2026-11-14, le dépôt public est la **seule source** des corrigés brut et guidé publiés :
Markdown, figures SVG et méta publique, sous CC BY 4.0 (scripts sous MIT). On ne modifie plus
les corrigés publiés dans prepa, ni sur une branche de données. Le dépôt est annoncé sur
`/contribuer` et dans le menu Outils de chaque fiche (`DEPOT_CORRIGES_URL` dans
`apps/web/src/lib/marque.ts`, liens de `apps/web/src/lib/github.ts`).
Il ne contient **ni sujets, ni rapports de jury, ni revues** : sa CI échoue si un fichier
`revue*`, `rapport*` ou `sujet*` apparaît.

Les `.tex` et `.pdf` ne sont **pas versionnés** (retirés de tout l'historique le 2026-11-14) : ils
sont compilés depuis le Markdown à chaque publication.

## Qui héberge quoi

| Où | Quoi |
|---|---|
| `knoel99/corriges-concours` | `<année>/<banque>/<slug>/{brut,guide}.md`, `figures/*.svg`, `meta.json` ; `scripts/verifier.py` (forme) ; `scripts/exporter/` (Markdown → LaTeX → PDF, pandoc + lualatex) ; CI |
| prepa | code du site ; `.github/workflows/publication-r2.yml` (compile et envoie, avec les clés R2) ; `outils/depot-public/` |
| Cloudflare R2 | ce que le site sert : `corriges/<slug>/{brut,guide}.{md,pdf,tex}`, `corriges/<slug>/figures/*.svg` |
| Render | l'API relit R2 à chaque déploiement (`sync_catalog_from_r2`) et sert les PDF depuis R2 |

## Le circuit

```text
PR sur corriges-concours ──CI : forme, tests, compilation des épreuves modifiées (PDF en artefact)
        │ fusion sur master
        ▼
repository_dispatch « corriges-publies » (ou le run de la nuit)
        ▼
prepa / publication-r2.yml : checkout du dépôt public → scripts/exporter --pdf (incrémental)
        → vers_publication.py (format plat) → contrôle sans marque → sync_docs_to_r2 → R2
        → deploy hook Render de bellecopie-api (facultatif, 10 min après la dernière publication)
        → sync_catalog_from_r2 → site
```

Deux secrets facultatifs rendent le circuit automatique de bout en bout :

- `PREPA_DISPATCH_TOKEN`, dans les secrets Actions de **corriges-concours** : un jeton GitHub à
  grain fin limité au dépôt `knoel99/prepa`, permission « Contents : Read and write » (requise par
  l'API `dispatches`). Sans lui, la publication part la nuit suivante (03:17 UTC), ou à la main.
- `RENDER_DEPLOY_HOOK_API`, dans les secrets Actions de **prepa** : l'URL du deploy hook de
  `bellecopie-api` (Render → service → Settings → Deploy Hook). Sans lui, le site lit les
  nouveaux fichiers au prochain déploiement de l'API.

La fiche lit la provenance publique dans `corriges/<slug>/meta.json`. Elle montre la date
et le modèle de révision lorsqu'ils sont renseignés, puis renvoie vers les commits GitHub
du dossier qui contient les deux versions. Le journal `contributions[]` conserve les phases et
tours de rédaction, relecture, retouches et vérification, avec leurs valeurs historiques et leur
périmètre. Les lignes sous la mention non officielle reprennent le rôle et les valeurs groupées
de la session, par exemple `**Rédaction** · GPT-6.2 Astra Ultra standard`. Les champs inconnus
sont explicités, par exemple `**Révision** · GPT-6.2 Sol High · vitesse non renseignée`.
Le versement les inscrit dans les deux Markdown avant compilation LaTeX et PDF. Le JSON
public et l’export plat conservent le journal détaillé. La route des documents donne accès
aux versions destinées à la lecture.

Publication à la main :

```bash
gh workflow run publication-r2.yml -R knoel99/prepa -f type=corriges                    # plan seul
gh workflow run publication-r2.yml -R knoel99/prepa -f type=corriges -f dry_run=false   # envoi
```

## Outils de `outils/depot-public/` (prepa)

| Fichier | Rôle |
|---|---|
| `vers_publication.py` | arborescence publique (+ `.tex`/`.pdf` compilés) → dossier plat de `sync_docs_to_r2 --corriges-dir` |
| `construire_depot.py` | verse dans le dépôt public des corrigés neufs de `data/generated/corriges` (Markdown, SVG, méta publique) et réécrit `INDEX.md` |

## Correspondance des fichiers

| Dépôt public (`<année>/<banque>/<slug>/`) | Format plat publié (`vers_publication.py`) |
|---|---|
| `brut.md`, `guide.md` | `corrige-brut_<slug>.md`, `corrige-guide_<slug>.md` |
| `brut.tex`/`.pdf`, `guide.tex`/`.pdf` (compilés, non versionnés) | `corrige-{brut,guide}_<slug>.{tex,pdf}` |
| `figures/<nom>.svg` | `figures/<slug>/<nom>.svg` |
| lien `](figures/<nom>.svg)` | lien `](figures/<slug>/<nom>.svg)` |
| `meta.json` (slug, épreuve, questions, rédaction, figures) | `corrige_<slug>.meta.json` (même contenu + `sorties`) |

`<banque>` est le premier segment du slug, `<année>` le dernier. Sur les 148 épreuves de 2026,
`vers_publication.py` redonne à l'octet près le Markdown et les SVG de la dernière branche de
données (`archive/donnees/corrections-2026-11-12`), et `scripts/exporter` les mêmes `.tex` que
ceux qui étaient versionnés.

## Recevoir une correction

1. **Relire la PR** sur le dépôt public : CI verte (forme, tests, compilation), correction juste
   (sujet, rapport du jury, programme ; l'agent `relecteur-corrige` peut aider), seuls des
   `.md`, des figures et éventuellement la liste `figures` de `meta.json` touchés. Le PDF compilé
   est dans l'artefact `pdf` du run.
2. **Fusionner** en commit de fusion (« Create a merge commit », `merge_method=merge`), jamais en
   squash. La publication suit d'elle-même (voir plus haut).

## Un commit par épreuve

Depuis le 17 décembre 2026, chaque commit du dépôt public ne touche qu'une épreuve
(`AAAA/banque/slug/`) ; les fichiers communs (INDEX.md, scripts) ont leurs propres commits.
L'historique antérieur a été réécrit ainsi (`master` sauvegardé dans la branche
`sauvegarde/master-avant-reecriture`, à garder : les liens `attestation_historique` des
`meta.json` pointent vers ses commits). Les PR sont fusionnées en commit de fusion pour garder ce
découpage, et la colonne « Modifications » du tableau des modèles pointe vers le commit de chaque
révision (`provenance.adresses_diff`). `outils/depot-public/resigner_depot.py` réécrit ce tableau
sur les épreuves déjà publiées, un commit par épreuve.

## Ajouter des corrigés neufs

Le moteur et les sessions de rédaction produisent toujours leurs corrigés dans
`data/generated/corriges/` (`docs/CORRIGES.md`). Pour les publier :

```bash
git clone https://github.com/knoel99/corriges-concours ../corriges-concours
cd ../corriges-concours && git switch -c corriges/<nom>
python3 -I ../prepa/outils/depot-public/construire_depot.py ../prepa/data/generated/corriges .
python3 scripts/verifier.py                       # doit finir par « 0 erreur(s) »
python3 scripts/exporter/exporter.py --pdf <slug> ...
git add -A && git commit -m "Corrigés : <lot>" && git push -u origin corriges/<nom>   # puis PR
```

`construire_depot.py` écrase les épreuves qu'il verse : ne l'employer que pour des slugs neufs,
ou après avoir vérifié qu'aucune correction n'a été fusionnée sur le dépôt public depuis.

## Historique

- 2026-11-12 : arborescence initiale, 148 épreuves de la session 2026, construite depuis
  `donnees/corrections-2026-11-12` (tag `archive/donnees/corrections-2026-11-12`), sans
  l'historique de prepa (knoel99/corriges-concours#1), puis garde CI des fichiers interdits.
- 2026-11-14 : le dépôt public devient la seule source. `.tex`/`.pdf` retirés de l'historique
  (réécriture de `master`, pack 86 Mo → 6 Mo) ; l'exporteur LaTeX quitte prepa pour
  `scripts/exporter/` ; `publication-r2.yml` lit le dépôt public ; `rapatrier.py` et la commande
  `bellecopie exporter-corriges` sont retirés.
