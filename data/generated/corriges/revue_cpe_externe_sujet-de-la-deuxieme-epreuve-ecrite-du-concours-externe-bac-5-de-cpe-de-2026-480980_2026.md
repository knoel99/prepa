# Revue — cpe_externe_sujet-de-la-deuxieme-epreuve-ecrite-du-concours-externe-bac-5-de-cpe-de-2026-480980_2026

Relecture de la production du corrigé (brut et guidé) pour la deuxième épreuve écrite du concours externe bac + 5 de CPE, session 2026 — « Analyse d’une situation éducative », dossier « l’École inclusive ».

## Sources lues

- `data/sources/annales/cpe_externe_sujet-de-la-deuxieme-epreuve-ecrite-du-concours-externe-bac-5-de-cpe-de-2026-480980_2026/sujet.txt`, lu **en entier** (540 lignes, 32 863 octets) : page de garde (CHE CPE 2, session 2026, concours externe, « Analyse d’une situation éducative », durée 5 heures, interdiction de tout ouvrage, dictionnaire et matériel électronique y compris la calculatrice, anonymat, copie blanche éliminatoire), libellé du sujet en deux parties (Partie 1 : document de synthèse sur la place et le rôle de la vie scolaire dans l’implantation d’une ULIS au collège XY, enjeux de l’École inclusive, environnement favorisant le bien-être et la réussite scolaire des élèves d’ULIS ; Partie 2 : projet annuel structuré mobilisant les personnels de la vie scolaire), page des codes (CHE / 030E / épreuve 102 / matière 9378), puis les **onze documents du dossier** (extraits lisibles, voir limites ci-dessous).
- `data/sources/annales/cpe_externe_sujet-de-la-deuxieme-epreuve-ecrite-du-concours-externe-bac-5-de-cpe-de-2026-480980_2026/sujet.pdf` : présent à côté du `.txt` ; non ouvert (binaire), le `.txt` porte la couche de texte.
- `docs/CORRIGES.md` (doctrine, section « Épreuves rédactionnelles » appliquée strictement), `data/generated/corriges/_ref/exemple_brut.md` et `data/generated/corriges/_ref/exemple_guide.md` (forme), ainsi que les corrigés publiés voisins (`corrige-brut_bce_ecg_synthese-de-textes-escp-hec_2024.md`, `corrige-brut/guide_bce_bel_synthese-de-textes-escp-hec_2026.md`, `revue_bce_bel_synthese-de-textes-escp-hec_2026.md`) pour le gabarit et la revue.

## Limites de la source et décisions retenues

| Élément | Problème | Gravité | Décision retenue |
|---|---|---|---|
| Document n° 3 (formulaire première demande GEVA-Sco, CNSA) | Fourni sous forme d’URL seule ; le contenu du formulaire n’est pas dans l’extraction textuelle | majeure (contenu) | Aucun contenu de formulaire décrit ou inventé ; le document est mobilisé pour ce que son titre et le libellé du dossier établissent (guide d’évaluation des besoins de compensation en matière de scolarisation), et la limite est signalée dans les présentations des deux corrigés et ici |
| Documents n° 2, 4 et 11 | Extraits tronqués (« […] ») dans le `.txt` | mineure | La copie et le guidé ne s’appuient que sur les passages lisibles ; aucune reconstitution des passages manquants |
| Citations entre guillemets | Risque de citation inexacte (apostrophes droites ou courbes selon les documents dans l’extraction) | mineure | Relecture quote par quote : chaque extrait entre guillemets dans le brut et le guidé est reproduit tel quel du `sujet.txt` (apostrophes comprises) ; le reste est paraphrasé sans guillemets |
| Longueur de la copie | Le sujet n’impose aucun nombre de mots | — | Aucun `*(N mots)*` exigé ni ajouté (réservé aux épreuves à contrainte de longueur) |
| Rapport de jury de l’épreuve | Aucun rapport CPE 2026 disponible dans le dépôt | — | Bloc `[!JURY]` du guidé appuyé uniquement sur les exigences de rédaction telles que l’énoncé les formule (anonymat, signalement des erreurs d’énoncé, interdictions) ; aucune phrase de rapport inventée |

## Choix de production

- Épreuve **rédactionnelle** (analyse d’une situation éducative avec dossier, en deux parties, sans questions numérotées) : gabarit **synthèse** de `docs/CORRIGES.md` appliqué strictement — pas de `### Q<n>`.
- **Brut** : `## Présentation du sujet`, puis la copie rédigée complète (Partie 1 : note de synthèse problématisée confrontant les onze documents, séparateurs `* * *`, aucun titre `##` ni numérotation « I. » / « 1) » dans le corps ; puis Partie 2 : projet annuel structuré en axes à amorces en gras), ligne `**Problématique** : …` placée après la signature, puis `## Bilan`.
- **Guidé** : `## Présentation du sujet` (consignes, rappels de cours, gestion du temps), `## Analyse du dossier` (`### Document 1` à `### Document 11`, chacun avec 1 à 2 `> [!INDICATION]` puis sa `#### Solution`), `## Problématique`, `## Plan détaillé` (tableau de confrontation + `### Partie I`, `### Partie II`, `### Partie III` pour le projet annuel, chacune avec indications graduées puis `#### Solution` à puces en gras `- **I.1 — …**`), `## Pièges à éviter` (`[!PIEGE]`, `[!JURY]`), `## Bilan`. Un `> [!INDICATION]` précède **chaque** `#### Solution`.
- **Trois fichiers exactement** écrits dans `data/generated/corriges/_lot/cpe_externe_sujet-de-la-deuxieme-epreuve-ecrite-du-concours-externe-bac-5-de-cpe-de-2026-480980_2026/`, **pas de `meta.json`** (instruction de la tâche).
- En-têtes conformes à l’instruction : `# CPE Externe — Sujet de la deuxième épreuve écrite du concours externe bac + 5 de CPE de 2026-480980 2026 · Corrigé` (guidé : `· Corrigé guidé`), avertissement en italique, signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée`.

## Vérifications de forme effectuées

- En-tête `#`, avertissement `*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*`, signature en troisième ligne dans les deux fichiers ; sections `## Présentation du sujet` et `## Bilan` présentes dans le brut **et** le guidé ; aucune `### Q<n>`.
- Brut : aucun bloc d’encadré pédagogique (`[!INDICATION]` etc.) ; copie sans titre `##` dans le corps, séparateurs `* * *` ; ligne `**Problématique**` après la signature.
- Guidé : 15 `#### Solution` (11 documents + problématique + 3 parties), chacune précédée d’au moins un `> [!INDICATION]` ; rappels de cours en présentation et en bilan ; blocs `[!PIEGE]` ×3 et `[!JURY]` ×1.
- LaTeX : aucune formule mathématique dans ce corrigé (épreuve littéraire) — donc aucun bloc `$$…$$`, pas de `\begin{align}`, `\newcommand`, TikZ ni matrice `pmatrix` ; règle « une relation par bloc » non applicable.
- Aucun caractère de contrôle ; UTF-8 ; français soigné ; pas d’emoji.
- **Taille** : brut = 26 196 octets, guidé = 40 278 octets, **rapport ≈ 1,54** (au-delà du minimum de 1,2 exigé).

## Compteurs

- Erreurs majeures trouvées à la relecture et corrigées : **0** (aucun contresens sur le dossier, aucune référence inventée, aucune citation fabriquée, aucun contenu du GEVA-Sco inventé).
- Erreurs mineures trouvées et corrigées : **2** — (1) amorces d’axes du projet annuel uniformisées en gras sans numérotation visible, pour respecter « pas de « I. » / « 1) » dans le corps du brut ; (2) apostrophes des citations relevées une à une sur le `sujet.txt` (droites dans les docs 1, 2, 9 ; courbes dans les docs 4 à 8, 10, 11).
- Questions non traitées : **0** (les deux parties du sujet sont traitées dans le brut et le guidé ; les 11 documents sont analysés et mobilisés).
- Incertitudes restantes : le contenu textuel du formulaire GEVA-Sco (doc. 3, URL seule) et les passages tronqués des docs 2, 4 et 11 — à compléter si une extraction plus complète du PDF est déposée.
