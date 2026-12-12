# Revue — bce_bel_synthese-de-textes-escp-hec_2026

Relecture de la production du corrigé (brut et guidé) pour l’épreuve BCE BEL — Étude et synthèse de textes (ESCP-HEC), session 2026.

## Sources lues

- `data/sources/annales/bce_bel_synthese-de-textes-escp-hec_2026/sujet.txt`, lu **en entier** (42 lignes, 1 592 octets) : il ne contient que la **page 1 de consignes** (« Page 1 sur 76 »), suivie de sauts de page.
- `data/sources/annales/bce_bel_synthese-de-textes-escp-hec_2026/sujet.pdf` (5 073 825 octets, 76 pages) : **fichier binaire non lisible** par l’outil de lecture de fichiers ; les pages 2 à 76 (les trois textes du dossier) sont des pages scannées sans couche de texte, et aucune transcription OCR n’est déposée dans le dépôt.
- `docs/CORRIGES.md` (doctrine, section « Épreuves rédactionnelles » appliquée), `docs/BAREME-DISSERTATION.md` (rapport BCE 2025 de la même épreuve, pour les rappels de cours et les blocs `[!JURY]`), `data/generated/corriges/_ref/exemple_brut.md` et `exemple_guide.md` (forme).

## Limite majeure rencontrée : le dossier est illisible dans la source textuelle

| Élément | Problème | Gravité | Décision retenue |
|---|---|---|---|
| Pages 2–76 du sujet = les trois textes à synthétiser | Pages scannées sans couche de texte ; PDF binaire illisible en lecture de fichiers ; pas d’OCR dans le dépôt | majeure | **Aucune synthèse de contenu rédigée** (règle « n’invente rien ») : méthode complète de l’épreuve + consignes déductibles de la page 1 fournies dans le brut et le guidé ; limite signalée ici et dans la présentation des deux corrigés |
| Problématique | Non déductible sans les textes | majeure | Ligne `**Problématique**` présente dans le brut, marquée « non déductible de la source textuelle » ; aucune question inventée |
| Copie modèle et ligne `*(N mots)*` | Impossible sans le contenu des textes | majeure | Aucun nombre de mots fictif ; le brut explique en fin de corps pourquoi aucune copie chiffrée n’est proposée |
| Auteurs, titres, dates, thèmes des trois textes | Inconnus | majeure | Sections « Document 1/2/3 » du guidé marquées « non lisibles dans la source textuelle » et consacrées à la méthode de repérage à la lecture |

- **Consignes relevées sur la page 1 du sujet** : 300 mots, tolérance de 10 % en plus ou en moins (270–330) ; synthèse des trois textes en confrontant les divers points de vue **sans aucune appréciation personnelle** et **en évitant autant que possible les citations** ; **décompte par 50 mots** ; **nombre de mots en fin de copie** ; aucun document autorisé ; calculatrice et matériel électronique interdits ; erreur d’énoncé à signaler sur la copie. Code sujet 304 ; conception ESCP BS – HEC Paris ; filières économique et commerciale et littéraire ; voie générale, voie technologique, programmes ENS ULM A/L et ENS Lyon ; mardi 28 avril 2026, 8 h–12 h (4 h).

## Choix de production

- Gabarit **synthèse** de `docs/CORRIGES.md` appliqué strictement : pas de `### Q<n>` ; brut avec `## Présentation du sujet` et `## Bilan` (instruction de la tâche), corps sans titre `##` ni numérotation « I. » / « 1) », séparateurs `* * *` ; guidé avec `## Analyse du dossier` (trois documents), `## Problématique`, `## Plan détaillé` (tableau de confrontation + trois `### Partie`), `## Pièges à éviter`, `## Bilan`.
- `> [!INDICATION]` avant **chaque** `#### Solution` du guidé (documents, problématique, trois parties) ; indications graduées orientant la méthode, sans jamais donner de résultat ; rappels de cours en présentation et en bilan.
- Blocs `[!JURY]` du guidé appuyés **uniquement** sur le rapport BCE 2025 de la même épreuve (cité « rapport 2025 », citations exactes relevées dans `docs/BAREME-DISSERTATION.md`) ; aucune citation de jury inventée.
- **Trois fichiers exactement** écrits dans `data/generated/corriges/_lot/bce_bel_synthese-de-textes-escp-hec_2026/`, **pas de `meta.json`** (instruction de la tâche).
- En-têtes conformes à l’instruction : `# BCE BEL — Synthèse de textes (ESCP-HEC) 2026 · Corrigé` et `· Corrigé guidé` ; avertissement en italique ; signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée`.

## Vérifications de forme effectuées

- Pas de `\begin{align}`, de `\newcommand`, de TikZ, ni de matrice `pmatrix` (aucune maths dans ce corrigé) ; **aucun bloc `$$…$$`**, donc rien à apparier ; règle « une relation par bloc » non applicable.
- Aucun caractère de contrôle ; UTF-8 ; français soigné ; pas d’emoji.
- Sections requises présentes dans le brut et le guidé ; pas de `### Q` ; encadrés d’indication réservés au guidé.
- **Taille** : brut = 8 029 octets, guidé = 14 297 octets, **rapport ≈ 1,78** (au-delà du minimum de 1,2 exigé).

## Compteurs

- Erreurs majeurs inventées dans les corrigés : **0** (aucun contenu de texte, aucun auteur, aucune citation, aucune problématique fabriqués).
- Erreurs mineures : **0**.
- Incertitudes restantes : le contenu des trois textes, leur thème commun et leurs auteurs — tout ce qui aurait permis une copie modèle chiffrée. À compléter si une transcription OCR du PDF est déposée dans le dépôt.
