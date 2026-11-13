# Prompt public : comment nos corrigés sont réellement produits

L'onglet **Prompt** d'une fiche (`?doc=prompt`) permet à un visiteur de reproduire nos
corrigés avec sa propre IA. Ce document consigne la chaîne **réellement suivie**, reconstituée
à partir des métadonnées (`.meta.json`) des tags `archive/corriges-2026-lot-*` et
`archive/figures-2026-lot-*`, des prompts du moteur et des prompts de session. Rien n'y est
supposé : ce qui n'est pas consigné est signalé comme tel.

Code : `bellecopie.generation.prompt_public` (fonction pure) → `GET /api/catalog/epreuves/<slug>/prompt/`
(`apps/api/catalog/prompt_vue.py`) → `components/PromptPublic.tsx`.

## La chaîne en trois étapes

### 1. Copie IA source

Deux origines, selon l'épreuve (champ `modele.provider` de `copie_<slug>_<provider>_latex.meta.json`) :

| Origine | Épreuves 2026 | Modèle | Niveau | Effort | Prompt |
|---|---|---|---|---|---|
| Moteur (`bellecopie copie`, `scripts/generer_corriges_2026.sh`) | 8 épreuves X / X-ENS (`provider: opus`) | `claude-opus-4-8` | non écrit dans la méta ; défaut du lanceur : `programme` | `high` | `prompts/copy.py` : `system_prompt(..., style="concours", format="latex")` + `user_instructions()` |
| Session Claude Code (`provider: claude-code`) | 132 autres épreuves | `claude-opus-5` pour 18 d'entre elles, **non consigné** pour les 114 autres | `programme` pour 20, **non consigné** pour les autres | `high` quand il est consigné | **non consigné** : le prompt de ces sessions n'est pas dans le dépôt |

Pour le moteur, le message suit `llm/anthropic_provider.py` : documents en tête
(`<document><source>…</source>…</document>`), dans l'ordre **programmes officiels** (Markdown issu
de l'OCR, millésime choisi par `corpus.millesime.programme_pour_annee`), **sujet** (PDF), puis
**rapport du jury** de l'épreuve s'il existe (jamais en 2026 : rapports pas encore parus), et la
tâche en dernier. Le prompt système = en-tête `_ENTETES["concours"]` + `<contexte>`,
`<methodologie>`, `<regles_de_redaction>`, `<fidelite_au_rapport>`, `<format_de_sortie>` +
`_FORMAT_LATEX` (préambule imposé, schémas TikZ).

### 2. Relecture : corrigé brut et corrigé guidé

Une session Claude Code par lot (`docs/prompts/corriges-lot.md`), un sous-agent par épreuve.
Méta `corrige_<slug>.meta.json` : `modele.model` = `claude-opus-5-5` pour 112 épreuves,
**non consigné** pour 28. Le sous-agent :

1. lit le sujet PDF en entier et liste les questions ;
2. lit la copie IA source (`.tex` + méta) ;
3. refait chaque question **indépendamment** avant de lire la copie, vérifie calculs, unités,
   code et programme, et écrit la revue `revue_<slug>.md` (erreurs majeures / mineures) ;
4. **réécrit** (pas de conversion mécanique) le corrigé brut selon `docs/CORRIGES.md` ;
5. écrit le corrigé guidé (présentation, indications graduées, `#### Solution`, encadrés
   `[!METHODE]`, `[!PIEGE]`, `[!JURY]` seulement s'ils apportent quelque chose, bilan) ;
6. passe `scripts/verifier_corriges.py`.

`[!JURY]` ne s'appuie que sur `rapport_reference` : le rapport d'une **session antérieure** de la
même épreuve quand il existe (8 épreuves, dont `x-ens_mp_maths-a_2026` → rapport 2025), sinon
sur des exigences générales, sans citation.

### 3. Figures

Session par lot (`docs/prompts/figures-lot.md`) : repérage des endroits où un schéma aide,
dessin en SVG autonome (skill `schematic-figure`), insertion comme image Markdown dans les deux
corrigés, liste `figures` dans la méta.

## Deux exemples

**`mines-ponts_mp_maths-2_2026`**
- Copie IA : session Claude Code, `claude-opus-5`, niveau `programme`, effort `high`, sortie LaTeX
  (99 415 caractères).
- Relecture : `claude-opus-5-5`, 30 questions, 0 erreur majeure et 4 mineures dans la copie
  source, pas de rapport de référence.
- Figures : 3 (Q2, Q4, Q7).

**`x-ens_mp_maths-a_2026`**
- Copie IA : moteur, `claude-opus-4-8`, effort `high`, `max_tokens` 128 000, 12 min 34 s, 2,35 $,
  sortie LaTeX ; niveau non écrit dans la méta (défaut du lanceur : `programme`).
- Relecture : `claude-opus-5-5`, 34 questions, 0 erreur majeure et 6 mineures, rapport de
  référence = rapport 2025 de Maths A MP-MPI.
- Figures : 2.

## Ce que fait le prompt public

`prompt_public()` condense les trois étapes en une demande, pour une IA quelconque :

- **Documents à joindre** : sujet officiel (URL de la banque, sinon le PDF hébergé), rapport du
  jury de l'épreuve s'il existe, sinon le rapport de la session précédente quand la fiche existe,
  et programmes officiels de première et seconde année du bon millésime (URL du manifeste
  `corpus/manifest.py`, même résolution que le moteur : `corpus.millesime.selection`, partagée,
  avec les mêmes replis — chimie hors PC → physique-chimie du niveau, informatique → tronc
  commun, filière composée « MP-MPI » → programme MP, « Physique et SI » → physique et SII).
  **Banque « lien seulement » (ECRICOME)** : le « rapport » du registre est le PDF d'annales,
  qui contient aussi le corrigé officiel. Choix retenu : garder le lien (l'utilisateur y trouve
  le rapport), libellé « Annales officielles … (PDF : sujet, corrigé officiel, rapport du
  jury) » et avertissement explicite (n'en joindre que les pages du rapport, sans corrigé ni
  barème, ou aucun rapport) ; le prompt n'annonce que « les seules pages du rapport du jury,
  extraites des annales officielles sans le corrigé officiel » et dit au modèle d'ignorer tout
  corrigé officiel joint par erreur. L'avertissement suit le lien dans « Copier la liste ».
  Filière ou matière hors table : pas de lien inventé, une note dit quoi joindre.
- **Prompt brut / guidé** : dérivé, pas recopié. L'en-tête et les `<regles_de_redaction>` (et
  `<fidelite_au_rapport>` si un rapport est joint) sont lus dans `prompts/copy.py`. Les règles du
  brut, la structure et les règles du guidé, et le format commun sont lus dans `docs/CORRIGES.md`
  (sections par titre), nettoyés des renvois au dépôt. Hors mathématiques, seules les règles de
  rédaction générales sont gardées.
- **Production** : les étapes ci-dessus, avec le modèle, le niveau et l'effort lus dans les métas
  de la fiche (« non consigné » quand ils manquent).
- **Conseils** : joindre les PDF, découper par partie si le contexte est court, demander une
  relecture indépendante, vérifier les applications numériques.

Le texte est agnostique (ni marque, ni nom de site, ni chemin ou outil interne) :
`tests/engine/test_prompt_public.py` le vérifie.

## Épreuves rédactionnelles : la variante sans numérotation

Une dissertation ou une synthèse n'a pas de questions numérotées : le prompt « toutes les
questions, dans la numérotation exacte du sujet » n'y a pas de sens, et les règles de rédaction
du moteur (cas dégénérés, interversions, programmes MPSI et MP) non plus. La variante est
choisie **automatiquement** d'après la matière, par `bellecopie.redaction.genre_epreuve`.

**Règle de détection** (table locale, sans dépendre des codes matière de `corpus.millesime`) :
le libellé est normalisé (minuscules, sans accents, ponctuation remplacée par une espace), puis
cherché comme code exact, puis comme suite de mots entiers.

| Genre | Codes exacts | Suites de mots | Variante du prompt |
|---|---|---|---|
| `dissertation` | `esh`, `hggmc`, `hgg`, `culture-generale`, `cg` | « culture générale », « économie, sociologie et histoire », « histoire, géographie et géopolitique », « géopolitique », « esh », « hggmc » | sans numérotation, gabarit dissertation |
| `synthese` | `synthese`, `note de synthese` | « note de synthèse », « étude de synthèse », « synthèse de textes », « synthèse de documents », « contraction de texte », « résumé de texte » | sans numérotation, gabarit synthèse, dossier documentaire en entier |
| `etude_de_cas` | `management` | « management », « sciences de gestion » | numérotation des dossiers gardée, annexes en entier |

Hors table, et donc inchangés : français, philosophie, rédaction, composition française,
humanités, langues (épreuves mixtes déjà couvertes par la règle « épreuves littéraires »),
économie-droit (non encore lue). « Synthèse » seul, sans « de textes » ou « note de », n'est
pas un motif : une matière de chimie peut le porter. `tests/engine/test_redaction.py` vérifie la
table et que, sur tout le registre, seules les épreuves BCE rédactionnelles sont détectées.

**Ce que change la variante** (`_prompts_redactionnels`, dérivée de la section « Épreuves
rédactionnelles » de `docs/CORRIGES.md`) :

- `<documents>` : le PDF du sujet fait foi pour l'intitulé, les consignes et les documents.
  Pour une **synthèse**, le prompt dit que le dossier documentaire fait partie du sujet et
  entre en entier, chaque document lu en totalité ; la pièce « sujet » de l'onglet le rappelle,
  et la pièce « programme » dit qu'il n'y a rien d'autre à joindre. Culture générale : la pièce
  « programme » demande le texte du thème de l'année, sans lien inventé.
- **Brut** : `<copie_redigee>` (règles « Corrigé brut — copie rédigée ») à la place de
  `<regles_de_redaction>` et `<corrige_brut>` ; tâche : une copie complète sans titre ni
  numérotation apparente, ligne `**Problématique** : …` en tête ; pour une synthèse, sans avis
  personnel, dans la limite de mots, nombre de mots en dernière ligne.
- **Guidé** : la structure « gabarit dissertation » ou « gabarit synthèse » et les « Règles du
  guidé rédactionnel » ; `<regles_de_redaction>` reprend les règles de la copie rédigée sur les
  références, les exemples (dissertation seulement), les consignes et le dossier.
- Vérification finale : références (auteur, titre, date) au lieu des calculs ; pour une
  synthèse, attribution de chaque idée à son auteur et compte des mots.
- **Résumé de texte** (et contraction, `redaction.est_resume`) : gabarit synthèse, mais la tâche
  demande la thèse et le mouvement du texte dans son ordre, à la place de l'auteur ; le guidé
  commente les deux ou trois mouvements du texte ; vérification : ordre, contresens, mots.
- `<format>` sans la règle « Formules aérées » ; conseils propres (joindre le PDF entier,
  faire vérifier les références, lire le guidé dans l'ordre, plan possible et non unique).
- `<fidelite_au_rapport>` et le bloc « rapport antérieur » sont inchangés.

Une **étude de cas** garde le prompt à questions, avec la mention des annexes et des règles de
rédaction sans les règles d'analyse (cas dégénérés, interversions, programmes MPSI et MP).
