# Revue — bce_ecg_synthese-de-textes-escp-hec_2023

Relecture de la production du corrigé (brut et guidé) pour l’épreuve BCE ECG — Étude et synthèse de textes (ESCP-HEC), session 2023.

## Sources lues

- `data/sources/annales/bce_ecg_synthese-de-textes-escp-hec_2023/sujet.txt`, lu **en entier** (198 octets, 12 lignes) : il ne contient que la **page de garde** du sujet — « Code sujet : 304 », les marqueurs de pages « 1/5 » à « 5/5 » avec « Tournez la page S.V.P. », et la mention « IMPRIMERIE NATIONALE – 23 1113 – D’après documents fournis » (les caractères de contrôle de l’extraction brute, sauts de page, ne sont pas repris dans les corrigés).
- `data/sources/annales/bce_ecg_synthese-de-textes-escp-hec_2023/sujet.pdf` (4 846 747 octets) : **fichier binaire non lisible** par l’outil de lecture de fichiers ; les pages 2 à 5, qui portent les trois textes du dossier, sont des pages scannées sans couche de texte, et aucune transcription OCR n’est déposée dans le dépôt.
- `data/sources/annales/bce_bel_synthese-de-textes-escp-hec_2026/sujet.txt` (1 592 octets, lu en entier) : page 1 en clair du **même code 304**, d’où sont relevées les consignes de l’épreuve (300 mots ± 10 %, synthèse des trois textes, confrontation « sans aucune appréciation personnelle » en évitant autant que possible les citations, décompte par 50 mots, total en fin de copie, aucun document autorisé, calculatrice et matériel électronique interdits, erreur d’énoncé à signaler ; conception ESCP BS – HEC Paris ; 4 h, 8 h – 12 h).
- `docs/CORRIGES.md` (doctrine, section « Épreuves rédactionnelles » appliquée strictement), `docs/BAREME-DISSERTATION.md` (extraits publiés du rapport BCE 2025 de la même épreuve : critères, pénalités chiffrées, défauts relevés, convention de décompte, statistiques), `data/generated/corriges/_ref/exemple_brut.md` et `exemple_guide.md` (forme), ainsi que le corrigé publié de la session voisine du même code 304 (`_lot/bce_ecg_synthese-de-textes-escp-hec_2024`) pour la conduite éditoriale d’un dossier illisible.

## Limite majeure rencontrée : le dossier est illisible dans la source textuelle

| Élément | Problème | Gravité | Décision retenue |
|---|---|---|---|
| Pages 2–5 du sujet = les trois textes à synthétiser | Pages scannées sans couche de texte ; PDF binaire illisible en lecture de fichiers ; pas d’OCR dans le dépôt | majeure | **Aucune synthèse de contenu rédigée** (règle « n’invente rien ») : méthode complète de l’épreuve + consignes déductibles du code 304 fournies dans le brut et le guidé ; limite signalée ici et dans la présentation des deux corrigés |
| Problématique | Non déductible sans les textes | majeure | Ligne `**Problématique**` présente dans le brut, marquée « non déductible de la source textuelle » ; aucune question inventée |
| Copie modèle et ligne `*(N mots)*` | Impossible sans le contenu des textes | majeure | Aucun nombre de mots fictif ; le brut explique en fin de corps pourquoi aucune copie chiffrée n’est proposée |
| Auteurs, titres, dates, thème des trois textes | Inconnus | majeure | Sections « Document 1/2/3 » du guidé marquées « non lisibles dans la source textuelle » et consacrées à la méthode de repérage à la lecture |
| Jour et horaire exacts de la session ECG 2023 | Non lisibles dans la source (seul le millésime « 23 » de la mention d’imprimerie est lu) | mineure | Durée de 4 h (8 h – 12 h) attribuée explicitement au libellé du même code 304 (session 2026 en clair dans le dépôt) ; jour non renseigné |

- **Déductions retenues, et leur source** : le code 304 désigne l’épreuve « Étude et synthèse de textes » conçue par ESCP BS – HEC Paris (sujet 2026 du même code en clair dans le dépôt) ; le sujet 2023 fait 5 pages « d’après documents fournis » (marqueurs 1/5–5/5 et mention « 23 1113 » lus dans `sujet.txt`) ; les consignes et la durée sont celles du libellé du code 304 ; les critères, pénalités et convention de décompte cités viennent du rapport BCE 2025 de la même épreuve, dont les extraits publiés figurent dans `docs/BAREME-DISSERTATION.md`.
- **Pas de copie IA source** : il s’agit d’un corrigé original rédigé à partir de la source ; cette revue porte sur la provenance et les limites de la source plutôt que sur une relecture de copie.

## Choix de production

- Gabarit **synthèse** de `docs/CORRIGES.md` appliqué strictement : pas de `### Q<n>` ; brut avec `## Présentation du sujet` et `## Bilan`, ligne `**Problématique**` après la signature, corps sans titre `##` ni numérotation « I. » / « 1) », séparateurs `* * *` ; guidé avec `## Présentation du sujet`, `## Analyse du dossier` (trois documents), `## Problématique`, `## Plan détaillé` (tableau de confrontation + trois `### Partie`), `## Pièges à éviter`, `## Bilan`.
- `> [!INDICATION]` avant **chaque** `#### Solution` du guidé (trois documents, problématique, trois parties) ; indications graduées orientant la méthode, sans jamais donner de résultat ; rappels de cours en présentation, en plan détaillé et en bilan.
- Blocs `[!METHODE]`, `[!PIEGE]` et `[!JURY]` appuyés **uniquement** sur le rapport BCE 2025 de la même épreuve (cité « rapport 2025 », citations exactes relevées dans `docs/BAREME-DISSERTATION.md`) ; aucune citation de jury inventée.
- **Trois fichiers exactement** écrits dans `data/generated/corriges/_lot/bce_ecg_synthese-de-textes-escp-hec_2023/`, **pas de `meta.json`** (instruction de la tâche).
- En-têtes conformes à l’instruction : `# BCE ECG — Synthèse de textes (ESCP-HEC) 2023 · Corrigé` et `· Corrigé guidé` ; avertissement en italique ; signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée`.

## Vérifications de forme effectuées

- Pas de `\begin{align}`, de `\newcommand`, de TikZ, ni de matrice `pmatrix` (aucune maths dans ce corrigé) ; **aucun bloc `$$…$$`**, donc rien à apparier ; la règle « une relation par bloc » n’a pas d’objet ici.
- Aucun caractère de contrôle ; UTF-8 ; français soigné ; pas d’emoji.
- Sections `## Présentation du sujet` et `## Bilan` présentes dans le brut **et** dans le guidé ; pas de `### Q` ; encadrés d’indication réservés au guidé ; le brut ne contient aucun `[!INDICATION]`.
- **Taille** : brut = 9 524 octets, guidé = 19 686 octets, **rapport ≈ 2,07** (au-delà du minimum de 1,2 exigé).
- Les citations entre guillemets sont limitées au libellé du code 304 (sujet 2026 conservé en clair dans le dépôt) et aux extraits publiés du rapport BCE 2025 de la même épreuve (`docs/BAREME-DISSERTATION.md`).

## Compteurs

- Erreurs majeures inventées dans les corrigés : **0** (aucun contenu de texte, aucun auteur, aucune citation, aucune problématique, aucun décompte de mots fabriqués).
- Erreurs mineures : **0**.
- Questions non traitées de la source : **0** (la source textuelle ne contient que la page de garde ; il n’y a pas de question numérotée dans cette épreuve rédactionnelle).
- Incertitudes restantes : le contenu des trois textes, leur thème commun, leurs auteurs et leur répartition exacte sur les pages 2 à 5, ainsi que le jour exact de la session 2023 — tout ce qui aurait permis une copie modèle chiffrée. À compléter si une transcription OCR du PDF est déposée dans le dépôt.
