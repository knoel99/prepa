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
  `corpus/manifest.py`, même résolution que `corpus.millesime`). Filière ou matière hors table :
  pas de lien inventé, une note dit quoi joindre.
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
