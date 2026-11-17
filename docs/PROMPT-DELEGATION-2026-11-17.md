# Prompt à déléguer — suites du chantier banques (2026-11-17)

À coller tel quel dans une autre IA ayant accès à ce dépôt (`/home/kim/github/prepa`). Tout ce
qui ne coûte ni quota Claude ni API payante a déjà été fait par la session du 2026-11-17 ; ce
fichier ne garde que le reste.

---

## Contexte

Tu reprends le dépôt `prepa` (lis `CLAUDE.md`, `docs/PLAN-BANQUES.md`, `docs/PIPELINE.md`,
`docs/CORRIGES.md`, `docs/DEPOT-PUBLIC.md`). Écris code, commentaires et commits en français.
Règles de fusion : PR de branche, `make ci` vert, CI GitHub verte, fusion en squash, suppression
de la branche. Ne fusionne jamais une PR à la CI rouge.

Poste : il a le corpus, `MISTRAL_API_KEY` (`.env`), les identifiants R2 et la base de production
(`~/.config/bellecopie/{r2,prod}.env`, à charger avec `set -a; . …; set +a`, plus
`export DJANGO_DEBUG=true` pour les commandes `manage.py` ; ne jamais afficher ces valeurs).
Node 22 : `export PATH=~/.nvm/versions/node/v22.23.3/bin:$PATH` avant `make ci` (Node 20 ne
connaît pas `--experimental-strip-types`). Extras Python : `pip install -e ".[dev,ocr,viz,providers,capacite]"`.
Ce poste ne passe pas Cloudflare (Eduscol répond 403 même à un navigateur automatisé) : ne tente
pas de contourner, voir la tâche 4.

## Déjà fait (ne pas refaire)

- PR #347 : registre des nouvelles banques fusionné. #348 : niveaux `agreg`, `capes`,
  `capes-bac3` dans `corpus/millesime.py` (`programme_pour_annee(..., concours)`, suffixe
  `_2026`). #349 : ENM relit les archives à répertoire central périmé (`download._extraire_membre`),
  4 sujets ajoutés. #350 : plages INSP 2025/2026 dans `rapports_communs.py`.
- 71 dossiers `annales/{insp,iep,agregation,capes,bel,enm}_*` téléchargés, `make pipeline-r2`
  passé (fiches, 1594 fichiers R2). Geipi, Concours général, ECRICOME : lien seulement, jamais
  téléchargés.
- Corrigés BCE/ECRICOME 2025-2026 : versés dans `knoel99/corriges-concours` (PR #6 fusionnée),
  publication R2 lancée par le workflow `publication-r2.yml`.

## Tâches (dans cet ordre)

### 1. OCR des 9 programmes (Mistral, ≈ 0,002 $/page)

`bellecopie convert --batch` produit les `.md` de
`data/sources/programmes/programme_{agreg,capes,capes-bac3}_{maths,physique,chimie}_2026.pdf`.
Relis chaque `.md` (équations LaTeX, tableaux, pas de page vide). Vérifie
`bellecopie copie --niveau programme --concours Agrégation --filiere Maths --matiere "Analyse et probabilités" --annee 2026 --dry-run`
si l'option existe, sinon `python -c "from bellecopie.corpus import programme_pour_annee as p; print(p(2026,'Analyse et probabilités','Maths','Agrégation'))"`
(idem CAPES « Épreuve d'admissibilité 1 (bac+3) » → `capes-bac3`). Committe les `.md`
(`git add -f` si ignorés), PR, puis `make pipeline-r2` (les programmes partent vers R2).

### 2. Rapport 2025 de l'agrégation de maths (160 p., > 100 p. de l'API PDF)

Fichier : `data/sources/annales/agregation_maths_mathematiques-generales_2025/rapport.pdf` (même
document pour `…analyse-et-probabilites_2025`). Utilise l'agent `decoupeur-rapport` pour repérer
les pages de chaque épreuve, puis ajoute `AGREG_MATHS_2025` dans
`src/bellecopie/corpus/rapports_communs.py` sur le modèle d'`INSP_2025`/`INSP_2026` (plages à la
main, page de garde ajoutée en tête par `plan()`), étends `plan()` d'un paramètre, ajoute un test
de couverture dans `tests/engine/test_rapports_communs.py`. Le rapport 2026 n'est pas publié
(tâche 4) : ne pas inventer ses plages.

### 3. Génération des corrigés (quota Claude : la grosse dépense)

Épreuves, toutes avec sujet téléchargé (sauf mention) :

- Agrégation 2025 et 2026 (8 + 8) : `agregation_{maths,physique,chimie}_…`
- CAPES 2025 (4) et 2026 (8, dont 4 en bac+3)
- INSP 2025 et 2026 (5 + 5) : question contemporaine, économie, droit public, QRC, cas pratique
- IEP 2025 et 2026 (6 + 6 ; `iep_1a_questions-contemporaines_*` n'a pas de `sujet.pdf` : à signaler,
  pas à inventer)
- BEL 2025 (6) et 2026 (5)
- ENM 2025 (9)

Pour chaque épreuve : `bellecopie copie --niveau jury --concours <C> --filiere <F> --matiere "<M>" --annee <A> --provider opus --effort high`
(épreuves à rapport commun : utilise les extraits des tâches 2 et `rapports_communs.py`, sinon
`--niveau programme`), puis corrigés brut et guidé selon `docs/CORRIGES.md`. Épreuves
rédactionnelles (question contemporaine, questions contemporaines, note de synthèse, composition
française, philosophie, histoire…) : gabarit dissertation ou synthèse (`bellecopie.redaction`,
`docs/BAREME-DISSERTATION.md`) ; `question contemporaine(s)` est déjà dans `redaction.py`
(`DISSERTATION`), vérifie le gabarit pour la note de synthèse ENM et les QRC/cas pratiques
(gabarit « questions »). Les mathématiques/physique de l'agrégation et du CAPES suivent le
gabarit scientifique habituel.

Relecture obligatoire avant publication : agent `relecteur-corrige` (bloquants/majeurs/mineurs
comme `docs/AUDIT-2026.md`), applique les corrections, puis publication **par le dépôt public** :

```bash
git clone https://github.com/knoel99/corriges-concours ../corriges-concours
cd ../corriges-concours && git switch -c corriges/<lot>
python3 -I ../prepa/outils/depot-public/construire_depot.py ../prepa/data/generated/corriges .
python3 scripts/verifier.py            # « 0 erreur(s) »
git add -A && git commit -m "Corrigés : <lot>" && git push -u origin corriges/<lot>   # PR, CI verte, squash
gh workflow run publication-r2.yml -R knoel99/prepa -f type=corriges -f dry_run=false
```

N'y verse que des slugs neufs (`construire_depot.py` écrase). Les `.tex`/`.pdf` sont compilés par
le dépôt public.

### 4. À relever depuis un poste qui passe Cloudflare (action manuelle de l'utilisateur)

Sujets Concours général 2026 (Eduscol) ; confirmer les URL 2025 de
`corpus/banques_donnees/concours_general_2025.py` sur la page officielle « Sujets et rapports de
jury du concours général » ; sujets B/L 2026 de BEL (liens en 404 au 2026-11-17) ; rapport 2026
de l'agrégation de maths (non publié au 2026-11-17) ; rapport IEP 2026. Agent `collecteur-banque`
(une banque et une session par appel) puis `verificateur-sources`.

### 5. Clôture

`docs/PLAN-BANQUES.md` et `CLAUDE.md` à mettre à jour avec ce qui est fait ; vérifie le site avec
le skill `verify-site` sur les données de production une fois les corrigés publiés (familles
Enseignement, Fonction publique, Lettres et sciences sociales, Post-bac, fiches des nouvelles
banques, téléphone). Hors périmètre : Puissance Alpha et Avenir (formulaire), ELVi, admissions
parallèles.
