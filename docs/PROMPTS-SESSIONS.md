# Prompts pour les prochaines sessions Claude (cloud)

Ces tâches sont indépendantes les unes des autres. Chaque prompt se copie tel quel dans une
nouvelle session sur `knoel99/prepa`. L'état de départ est celui du 2026-11-12 : PR #300 à #306
fusionnées, publication R2 de `donnees/corrections-2026-11-12` faite.

Règles communes, déjà écrites dans chaque prompt : projet en français (code, commentaires,
commits, PR), commits terminés par `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`,
PR terminées par `🤖 Generated with [Claude Code](https://claude.com/claude-code)`. Une session
fusionne elle-même ses PR (squash) une fois la CI verte, puis supprime leur branche si le proxy
l'autorise. Une branche de données n'est jamais fusionnée : elle est archivée en tag. Voir CLAUDE.md,
« Fusion des PR et branches ».

---

## 0. À faire par toi, hors session cloud (accès à la base de prod)

1. Vérifier que le redéploiement de `bellecopie-api`, déclenché par les fusions sur master, a
   bien tourné. Son `preDeployCommand` lance `sync_catalog_from_r2`, qui met à jour le Markdown
   des corrigés **existants** depuis R2.
   - Contrôle : `https://sujet-corriges.ai/epreuves/ccinp_mp_physique_2026?doc=corrige&mode=brut`
     doit afficher « pseudo-période spatiale » dans la légende de la figure 1.
2. Créer en base les **8 corrigés de langues**, absents de la base parce que la synchro ne crée
   pas de ligne. Avec `DATABASE_URL` de prod, depuis un checkout de
   `donnees/corrections-2026-11-12` :
   ```bash
   cd apps/api && python manage.py ingest_catalog --corriges-dir ../../data/generated/corriges --fiches-par-filiere
   ```
   - Cette commande met aussi à jour les revues (`analyse`).
   - Contrôle : `https://sujet-corriges.ai/epreuves/centrale-supelec_tsi_anglais_2026` doit
     avoir l'onglet « Corrigé IA ».
3. Archiver la branche de données, selon la convention de docs/PIPELINE.md : tag
   `archive/donnees/corrections-2026-11-12`, puis suppression de la branche.
4. Créer le dépôt GitHub public **vide** `knoel99/corriges-concours`, puis lancer le prompt 1.

---

## 1. Dépôt public `corriges-concours`

```text
Tu travailles sur knoel99/prepa et knoel99/corriges-concours (ajoute ce dernier avec add_repo,
accès push). Lis d'abord CLAUDE.md de prepa (projet en français : code, commentaires, commits et
PR en français). Commits terminés par « Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com> »,
PR terminées par « 🤖 Generated with [Claude Code](https://claude.com/claude-code) ». Fusionne toi-même tes PR (squash)
une fois la CI verte, puis supprime leur branche (CLAUDE.md, « Fusion des PR et branches »).

Contexte : l'arborescence du dépôt public des corrigés est prête sur la branche orpheline
`outils/depot-public-pret` de prepa (148 épreuves 2026, un seul commit sans l'historique de prepa).
Elle a été construite par `outils/depot-public/construire_depot.py` (branche
donnees/corrections-2026-11-12, ou son tag archive/donnees/corrections-2026-11-12). Elle ne
contient ni sujets, ni rapports de jury, ni revues.

À faire :
1. Récupère `outils/depot-public-pret` et pousse-la comme branche `main` initiale de
   knoel99/corriges-concours (dépôt vide créé par le propriétaire). Si main existe déjà, ouvre une
   PR à la place.
2. Ajoute au dépôt public une CI GitHub Actions qui lance `python3 scripts/verifier.py` sur chaque
   PR (sans dépendance externe). Vérifie qu'aucun fichier `revue*`, `rapport*` ou `sujet*` n'est
   présent, et fais échouer la CI s'il en apparaît un.
3. Dans prepa, sur une branche dédiée : `apps/web/src/lib/marque.ts`, passe
   `DEPOT_CORRIGES_OUVERT` à true et `DEPOT_CORRIGES_URL` à
   https://github.com/knoel99/corriges-concours. Vérifie que la page /contribuer affiche le lien et
   les licences (lint, tests et build d'apps/web, puis le skill .claude/skills/verify-site/).
   Ouvre la PR.
4. Écris dans prepa `docs/DEPOT-PUBLIC.md` : comment reconstruire et republier le dépôt public
   après une nouvelle branche de données, et comment rapatrier dans prepa une PR de correction
   reçue sur le dépôt public (le .md du dépôt public correspond à
   data/generated/corriges/corrige-{brut,guide}_<slug>.md, figures en figures/<slug>/).
Rapport final : ce qui est poussé, les PR ouvertes, ce qui reste.
```

---

## 2. Piège `.gitignore` sur les branches de données

```text
Dépôt knoel99/prepa. Lis d'abord CLAUDE.md (projet en français : code, commentaires, commits et
PR en français). Commits terminés par « Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com> »,
PR terminées par « 🤖 Generated with [Claude Code](https://claude.com/claude-code) ». Fusionne toi-même tes PR (squash)
une fois la CI verte, puis supprime leur branche (CLAUDE.md, « Fusion des PR et branches »).

Problème : .gitignore (bloc « Repli legacy », vers la ligne 238) ignore
data/generated/corriges/*.md, *.pdf et *.json. Sur une branche de données, les corrigés déjà
suivis restent versionnés, mais un NOUVEAU fichier (nouveau corrigé, revue-programme_*,
revue_*, BILAN-*) est ignoré en silence. Le 2026-11-12, une session a perdu ainsi tous ses
nouveaux fichiers : le commit d6722bd les annonçait, mais ils n'y étaient pas.

À faire (branche dédiée, PR) :
1. Ajoute à scripts/verifier_corriges.py un contrôle qui liste les fichiers de
   data/generated/corriges/ présents sur disque, ignorés par git et non suivis
   (`git ls-files --others --ignored --exclude-standard`, hors `.construction/`). Il les signale
   comme erreur bloquante quand on est sur une branche `donnees/*`, comme avertissement sinon,
   avec la commande `git add -f …` à lancer. Le script doit continuer de fonctionner hors dépôt
   git, par exemple dans le dépôt public : dans ce cas, pas de contrôle.
2. Ajoute une cible `make donnees-add` (ou un script `scripts/ajouter_donnees.sh`) qui fait le
   `git add -f` des fichiers de corrigés nouveaux ou modifiés (md, tex, pdf, meta.json, revues,
   BILAN, figures/, sources annales/<slug>/ des épreuves concernées), sans jamais ajouter
   `.construction/`.
3. Documente le piège et la commande dans docs/PIPELINE.md et docs/CORRIGES.md.
4. Tests pytest pour le contrôle (dépôt git temporaire dans tmp_path). Lance ruff (src, apps/api,
   scripts) et pytest.
```

---

## 3. Reconversion OCR des 92 programmes 2021 (tableaux)

```text
Dépôt knoel99/prepa. Lis d'abord CLAUDE.md (projet en français : code, commentaires, commits et
PR en français). Commits terminés par « Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com> »,
PR terminées par « 🤖 Generated with [Claude Code](https://claude.com/claude-code) ». Fusionne toi-même tes PR (squash)
une fois la CI verte, puis supprime leur branche (CLAUDE.md, « Fusion des PR et branches »).

Contexte : la PR #300 (fusionnée) a versionné les .md OCR des programmes
(data/sources/programmes/programme_*_2021.md) et corrigé src/bellecopie/conversion/ocr.py. Mistral
OCR renvoie les tableaux à part (liens [tbl-N.md](tbl-N.md)), et le code les réinsère désormais.
Mais les .md versionnés ont été produits AVANT ce correctif : ils n'ont pas leurs tableaux. Or les
programmes officiels sont faits en grande partie de tableaux « notions / capacités exigibles ».

À faire :
1. Il faut une clé MISTRAL_API_KEY : demande-la avec request_credential (hôte api.mistral.ai) si
   elle n'est pas configurée. Installe l'extra ocr (`pip install -e ".[dev,ocr]"`).
2. Reconvertis tous les programmes 2021 dont le .md contient un lien `tbl-` ou dont le PDF
   contient des tableaux absents du .md. Ne garde jamais un .md moins complet que l'ancien. Une
   requête à la fois. Les PDF sont dans data/sources/programmes/.
3. Contrôle : aucun `](tbl-` restant ; pour chaque programme, un échantillon de tableaux comparé
   au PDF (pdftotext -layout). Signale les doublons connus (même PDF sous deux noms :
   ptsi/pt SI et info, pcsi/psi SI, tsi chimie/physique) : un seul OCR suffit, recopie le .md.
4. Commit des .md sur une branche, PR avec le bilan (nombre de tableaux réinsérés par fichier).
Aucune génération de corrigé.
```

---

## 4. Programmes manquants (MPSI)

```text
Dépôt knoel99/prepa. Lis d'abord CLAUDE.md (projet en français : code, commentaires, commits et
PR en français). Commits terminés par « Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com> »,
PR terminées par « 🤖 Generated with [Claude Code](https://claude.com/claude-code) ». Fusionne toi-même tes PR (squash)
une fois la CI verte, puis supprime leur branche (CLAUDE.md, « Fusion des PR et branches »).

Constat de la relecture « hors programme » du 2026-11-12 :
- le PDF du programme de physique MPSI 2021 manque : seul data/sources/programmes/
  programme_mpsi_physique_2021.md existe, sans ses tableaux ;
- programme_mpsi_maths.pdf est le programme MPSI 2013. Le PDF du programme MPSI 2021 de maths
  manque (le .md existe).
Utilise l'agent chercheur-programmes (.claude/agents/) : il trouve les PDF officiels (BO /
prepas.org rubrique 53), contrôle la page de garde (discipline, filière, année, millésime 2021),
dépose les fichiers selon la nomenclature, ajoute les URL au manifeste
(src/bellecopie/corpus/manifest.py, même format que les entrées voisines) et vérifie que
millesime.programme_pour_annee les résout. Relève aussi les autres programmes 2021 du manifeste
dont le PDF manque sur disque. Lance ruff et pytest, puis ouvre la PR.
```

---

## 5. Corrigés des 15 épreuves du lot L1 (ENS et X-ENS PSI 2026)

```text
Dépôt knoel99/prepa. Lis d'abord CLAUDE.md, docs/CORRIGES.md et docs/PLAN-BANQUES.md (projet en
français : code, commentaires, commits et PR en français). Commits terminés par
« Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com> », PR terminées par
« 🤖 Generated with [Claude Code](https://claude.com/claude-code) ». Fusionne toi-même tes PR (squash)
une fois la CI verte, puis supprime leur branche (CLAUDE.md, « Fusion des PR et branches »).

Contexte : la PR #304 a ajouté à src/bellecopie/corpus/banques.py (X_ENS_PSI_2026, ENS_2026) 15
épreuves 2026 sans corrigé : X-ENS PSI (Maths PSI, Modélisation, Physique PSI, Sciences
industrielles, Physique U), ENS (Maths C, Maths D, Informatique fondamentale, Physique C,
Chimie B) et ENS BCPST (Maths, Physique, Chimie, Biologie, Sciences de la Terre). Aucun rapport
2026 n'était publié le 2026-11-12.

À faire, sur une branche de données partie du tag archive/donnees/corrections-2026-11-12 (ou de
la branche donnees/corrections-2026-11-12 si le tag n'existe pas), nommée
donnees/corriges-l1-2026 :
1. Télécharge les sujets depuis les URL du registre (une requête à la fois, 1 s de pause) sous
   data/sources/annales/<slug>/sujet.pdf.
2. Avant de rédiger, vérifie si un rapport 2026 a paru entre-temps (pages ens.psl.eu
   « rapports-et-sujets-2026-{mp,mpi,pc,psi,bcpst} », ens-paris-saclay.fr annales PSI). Si oui,
   ajoute-le à RAPPORTS_2026 dans une PR de code séparée, avec une page de garde contrôlée.
3. Rédige pour chaque épreuve corrige-brut, corrige-guide, la méta (provider « claude-code »,
   model « claude-opus-5-5 », "source.copie": null) et revue_<slug>.md, selon docs/CORRIGES.md.
   Le modèle de forme est mines-ponts_psi_* pour la PSI et g2e_bcpst_* / agro-veto_bcpst_* pour
   la BCPST. Programme de la filière : lis les PDF de data/sources/programmes/ ; pour les maths
   ENS MP, PC et BCPST, n'emploie que des outils au programme ou fournis par l'énoncé. Aucune
   citation du jury sans rapport. Ces épreuves sont longues (jusqu'à 6 h) : un sous-agent par
   épreuve si besoin, quatre au plus en parallèle.
4. Figures si utiles (skill / doctrine docs/CORRIGES.md, légende en texte simple).
5. python3 scripts/verifier_corriges.py <slugs> : 0 erreur.
6. Verse les corrigés dans knoel99/corriges-concours (add_repo, accès push) :
   `python3 -I outils/depot-public/construire_depot.py data/generated/corriges <checkout>`, puis
   dans le dépôt public `python3 scripts/verifier.py` et
   `python3 scripts/exporter/exporter.py --pdf <slugs>` (paquets pandoc, texlive-luatex,
   latexmk, librsvg2-bin, texlive-science, texlive-latex-extra, texlive-lang-french) : 0 erreur.
   Ouvre la PR sur le dépôt public ; sa CI recompile les épreuves touchées.
7. Une fois la PR fusionnée, la publication part seule (ou lance publication-r2.yml de prepa avec
   -f type=corriges en dry_run, lis le plan, puis dry_run=false). Rapport : ce qui est publié.
```

---

## 6. Veille des rapports 2026 encore absents, puis révision « jury »

```text
Dépôt knoel99/prepa. Lis d'abord CLAUDE.md, docs/CORRIGES.md et docs/PLAN-BANQUES.md (projet en
français : code, commentaires, commits et PR en français). Commits terminés par
« Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com> », PR terminées par
« 🤖 Generated with [Claude Code](https://claude.com/claude-code) ». Fusionne toi-même tes PR (squash)
une fois la CI verte, puis supprime leur branche (CLAUDE.md, « Fusion des PR et branches »).

Contexte : docs/rapports-2026.tsv liste en `non_publie` les rapports encore absents au
2026-11-12 : Centrale-Supélec (toutes filières), CCINP TPC et TSI (physique-chimie, SI…), G2E,
Génie civil ATS, ENS et X-ENS PSI. Les corrigés correspondants sont en mode `aeration` (méta
revision.mode), donc sans citation du jury.

À faire :
1. Pour chaque banque, relève sur le site officiel si le rapport 2026 a paru (agent
   collecteur-banque, une banque par appel). Une URL n'entre que si elle a été vue sur la page
   officielle et contrôlée : 200, application/pdf, page de garde de la bonne épreuve et session.
   Ajoute-la à RAPPORTS_2026 (src/bellecopie/corpus/banques.py), mets à jour
   docs/rapports-2026.tsv et ouvre une PR de code. Pour un rapport commun de plus de 100 pages,
   utilise corpus/rapports_communs.py (agent decoupeur-rapport).
2. Si au moins un rapport a paru : sur une branche de données donnees/revision-jury-<banque>-2026,
   partie de la dernière branche ou du dernier tag de données publié, révise les corrigés
   concernés en mode « jury », comme les fichiers revue-jury_* et le bloc meta.revision existants
   (corrections de fond justifiées par le rapport, citations courtes, mot pour mot et sourcées).
   Ne touche ni aux figures ni aux légendes sans raison. Les encadrés [!JURY] actuels de ces
   corrigés sont des exigences générales de rédaction : remplace-les par des attentes réellement
   tirées du rapport quand il y en a.
3. verifier_corriges.py : 0 erreur ; export PDF : 0 erreur ; `git add -f` pour les nouveaux
   fichiers (piège .gitignore). Pousse, puis lance publication-r2.yml en dry_run, et l'envoi réel
   seulement si le plan est conforme.
Si aucun rapport n'a paru, ne fais que la mise à jour datée de docs/rapports-2026.tsv.
```

---

## 7. Lot L2 : annales 2015–2025 des banques d'ingénieurs

```text
Dépôt knoel99/prepa. Lis d'abord CLAUDE.md et docs/PLAN-BANQUES.md, § 1.3, 1.4 et 4 (projet en
français : code, commentaires, commits et PR en français). Commits terminés par
« Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com> », PR terminées par
« 🤖 Generated with [Claude Code](https://claude.com/claude-code) ». Fusionne toi-même tes PR (squash)
une fois la CI verte, puis supprime leur branche (CLAUDE.md, « Fusion des PR et branches »).

Objectif (lot L2) : déclarer les annales 2015–2025 (sujets et rapports) de Mines-Ponts, puis
Centrale-Supélec, puis CCINP, pour que le niveau `annales` du benchmark ne soit plus vide hors X.
Commence par le passage à un fichier de données par banque et par année, comme le propose le
§ 1.4 (corpus/banques/<banque>_<annee>.py ou TOML), sans changer l'API publique de
corpus.banques (BANQUES_EXTERNES, telechargements, epreuves_session, RAPPORTS_2026) ni les slugs.
Ensuite, une banque par PR : agent collecteur-banque (une banque et une session par appel), URL
vues sur la page officielle et contrôlées (200, application/pdf, page de garde). Aucune
génération. Tests : ruff, pytest, `cd apps/api && python manage.py test`. Mets à jour
PLAN-BANQUES.md.
```

---

## 8. Dette de lint dans `tests/`

```text
Dépôt knoel99/prepa. Lis CLAUDE.md (projet en français). Commits terminés par
« Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com> », PR terminées par
« 🤖 Generated with [Claude Code](https://claude.com/claude-code) ». Fusionne toi-même tes PR (squash)
une fois la CI verte, puis supprime leur branche (CLAUDE.md, « Fusion des PR et branches »).

`ruff check tests` signale des erreurs que la CI ne voit pas, puisqu'elle ne vérifie que src et
apps/api. Exemples : E501 dans tests/engine/test_latex.py:48, B905 dans
tests/engine/test_levels.py:82. Corrige-les toutes sans changer ce que testent les tests
(`zip(..., strict=False)` là où les longueurs diffèrent volontairement). Ajoute `tests` et
`scripts` au ruff de `make ci` et de .github/workflows/ci.yml. Lance `make ci`, puis ouvre la PR.
```

---

## Points à relire par un humain (pas de session)

Le détail est dans `data/generated/corriges/BILAN-CORRECTIONS-2026-11-12.md`, sur la branche ou le
tag de données :

- **ATS Anglais** : items 11, 69 (coquille d'énoncé « so as to not to ») et 86.
- **CCINP Anglais** : le rapport (p. 10) dit « de 20 à 30 ans », le document 1 dit « de 30 à 40 ans ».
- **Exemples factuels donnés de mémoire** dans les essais (Agro-Véto BCPST et TB, Banque PT LV B).
- **Relecture TSI** : le remplacement de la relation de van 't Hoff (Centrale TSI PC 1 Q13, PC 2
  Q29) suppose que le programme ne l'admet que fournie par l'énoncé.
