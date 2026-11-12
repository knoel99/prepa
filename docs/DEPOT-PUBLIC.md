# Dépôt public des corrigés (`knoel99/corriges-concours`)

Le dépôt public publie les **corrigés brut et guidé** (Markdown, LaTeX, PDF, figures) sous CC BY
4.0, et ses scripts sous MIT. Il est annoncé sur `/contribuer` (`DEPOT_CORRIGES_URL`,
`DEPOT_CORRIGES_OUVERT` dans `apps/web/src/lib/marque.ts`). Il ne contient **ni sujets, ni
rapports de jury, ni revues** : sa CI échoue si un fichier `revue*`, `rapport*` ou `sujet*`
apparaît.

Les outils vivent dans `outils/depot-public/` (version de `master`, qui fait foi ; les branches de
données peuvent en porter une copie plus ancienne) :

| Fichier | Rôle |
|---|---|
| `construire_depot.py` | `data/generated/corriges` → arborescence publique `<année>/<banque>/<slug>/` + `INDEX.md` |
| `rapatrier.py` | l'inverse, pour le Markdown, les figures et la liste des figures de la meta |
| `README.md`, `CONTRIBUTING.md`, `LICENSE`, `LICENSE-CODE`, `.gitignore` | copiés tels quels à la racine du dépôt public |
| `scripts/verifier.py` | contrôle de forme, sans dépendance, et refus des fichiers `revue*`/`rapport*`/`sujet*` |
| `.github/workflows/verifier.yml` | CI du dépôt public : `verifier.py` sur chaque PR et sur `master` (branche par défaut) |

## Correspondance des fichiers

| Dépôt public (`<année>/<banque>/<slug>/`) | prepa (`data/generated/corriges/`) |
|---|---|
| `brut.md`, `guide.md` | `corrige-brut_<slug>.md`, `corrige-guide_<slug>.md` |
| `brut.tex`/`.pdf`, `guide.tex`/`.pdf` | `corrige-{brut,guide}_<slug>.{tex,pdf}` |
| `figures/<nom>.svg` (et `.pdf`) | `figures/<slug>/<nom>.svg` |
| lien `](figures/<nom>.svg)` | lien `](figures/<slug>/<nom>.svg)` |
| `meta.json` (épreuve, questions, figures, rédaction) | `corrige_<slug>.meta.json` (meta complète, privée) |
| — | `revue_*`, `revue-jury_*` : jamais publiés |

`<banque>` est le premier segment du slug, `<année>` le dernier.

## Reconstruire et republier après une nouvelle branche de données

Une branche de données (`donnees/<nom>`, cf. `docs/PIPELINE.md`) porte la nouvelle version de
`data/generated/corriges/`. Une fois ses corrigés publiés sur le site :

```bash
git fetch origin donnees/<nom>             # ou le tag archive/donnees/<nom>
git worktree add ../donnees origin/donnees/<nom>
git clone https://github.com/knoel99/corriges-concours ../corriges-concours
cd ../corriges-concours && git switch -c donnees/<nom>

# 1. Repartir d'une arborescence vide (garder .git), puis reconstruire
find . -mindepth 1 -maxdepth 1 ! -name .git -exec rm -rf {} +
python3 -I ../prepa/outils/depot-public/construire_depot.py ../donnees/data/generated/corriges .
(cd ../prepa/outils/depot-public && cp -r .github .gitignore README.md CONTRIBUTING.md \
    LICENSE LICENSE-CODE scripts ../../../corriges-concours/)

# 2. Contrôles
python3 scripts/verifier.py                # doit finir par « 0 erreur(s) »
git status --short | head                  # relire : ajouts, suppressions, PDF régénérés

# 3. Publier par PR
git add -A && git commit -m "Corrigés : <nom de la branche de données>"
git push -u origin donnees/<nom>           # puis PR vers master
```

Repartir d'une arborescence vide fait aussi disparaître les épreuves retirées. Si une PR de
correction est ouverte sur le dépôt public au même moment, la rapatrier d'abord (section
suivante) : sinon la reconstruction l'écrase.

## Rapatrier une PR de correction reçue sur le dépôt public

Le dépôt public n'est **pas** la source : le site lit ce que la pipeline de prepa publie.
Une correction acceptée y est donc reportée dans prepa, sur une branche de données.

1. **Relire la PR** sur le dépôt public : la CI (`verifier.py`) doit passer, la correction doit
   être juste (sujet, rapport du jury, programme ; l'agent `relecteur-corrige` peut aider) et ne
   toucher que des `.md`, des figures et éventuellement la liste `figures` de `meta.json`. Une PR
   qui modifie des `.tex`/`.pdf` à la main est refusée : ils sont régénérés.
2. **Récupérer la branche de la PR** (sans la fusionner encore) :
   ```bash
   cd ../corriges-concours && git fetch origin pull/<n>/head:pr-<n> && git switch pr-<n>
   git diff --stat master...pr-<n>               # liste des slugs touchés
   ```
3. **Dans prepa**, sur une nouvelle branche de données partie de la dernière version publiée
   (branche `donnees/…` en cours, ou tag `archive/donnees/…` le plus récent) :
   ```bash
   git switch -c donnees/contribution-<n> archive/donnees/<dernière>
   python3 -I outils/depot-public/rapatrier.py ../corriges-concours data/generated/corriges <slug> [...]
   git diff --stat                              # seuls les corrigés de la PR doivent bouger
   ```
   `rapatrier.py` réécrit `corrige-{brut,guide}_<slug>.md` (liens de figures remis en
   `figures/<slug>/`), copie les figures dans `figures/<slug>/` et reporte la liste des figures
   dans `corrige_<slug>.meta.json` sans toucher au reste de la meta. Un aller-retour
   `construire_depot.py` → `rapatrier.py` sur les 148 épreuves de 2026 redonne les fichiers à
   l'octet près.
4. **Régénérer les PDF** : `bellecopie exporter-corriges --pdf` (ou `make corriges-pdf`), puis
   commiter (`git add -f` si `data/generated/` est ignoré sur la branche) et pousser la branche de
   données, en PR comme les autres données.
5. **Publier** sur le site comme toute branche de données (`publication-r2.yml`, puis
   `sync_catalog_from_r2` au déploiement, cf. `docs/PIPELINE.md`).
6. **Fusionner la PR du dépôt public** (le mainteneur), puis republier le dépôt public depuis la
   branche de données (section précédente) pour y faire entrer les `.tex`/`.pdf` régénérés.

## Historique

- 2026-11-12 : arborescence initiale, 148 épreuves de la session 2026, construite depuis
  `donnees/corrections-2026-11-12` (tag `archive/donnees/corrections-2026-11-12`), sans
  l'historique de prepa, posée sur le commit initial de `master` créé par GitHub
  (knoel99/corriges-concours#1), puis garde CI des fichiers interdits (#2).
