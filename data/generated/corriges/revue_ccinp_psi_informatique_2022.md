# Revue — ccinp_psi_informatique_2022

Relecture des deux corrigés (`corrige-brut_ccinp_psi_informatique_2022.md`, `corrige-guide_ccinp_psi_informatique_2022.md`) de l'épreuve CCINP PSI — Informatique 2022 (PSI5IN), rédigés à partir de `data/sources/annales/ccinp_psi_informatique_2022/sujet.txt` (extraction texte de `sujet.pdf`, 1099 lignes lues en entier).

**Périmètre et méthode de relecture.** Session en lecture/écriture de fichiers seule : **aucun programme n'a été exécuté** (pas de shell) ; les algorithmes Python ont été vérifiés ligne à ligne par inspection (parcours des indices, conditions, types attendus). Les 25 questions du sujet sont traitées, dans l'ordre, dans les deux corrigés. Aucun fichier `meta.json` n'a été écrit (consigne explicite du lot) ; aucune figure SVG n'a été produite (les schémas du sujet sont des images non OCRisées — voir limites ci-dessous — et aucun schéma nouveau n'a été jugé indispensable en SVG ; les schémas de posage/maillage sont décrits en texte).

## Limites de la source (extraction sans OCR)

Le sujet texte contient des images sans texte : figures 1 à 13 (profils des pièces, posages, schémas de triangulation, portière, courbes). Conséquence par question :

| Question | Élément image | Traitement retenu dans les corrigés |
|---|---|---|
| Q1 | Profil de la pièce 2 (figure 2) | Méthode donnée (P2[k] = altitude lue, x_k = k∆x) ; valeurs numériques non récupérables du texte — non inventées |
| Q3 | Profils des deux pièces de la figure 3 | Méthode complète (retournement, droites coïncidentes, d_k, critère de collision) ; conclusions déductibles de la légende textuelle (posage 1-3 sans collision, posage 1-2 avec collision en 3) |
| Q7 | Schémas de la figure 7 (figures du DR) | Séquence déduite du texte de l'énoncé (insertion de P4 dans [0,1,2], flip de l'arête P0P2 décrite explicitement) ; T final donné à l'ordre des indices près ; dessins décrits en texte |
| Q23 | Figure 12 (scénarios de posage) | Réponse argumentée sur les deux critères du posage optimal définis en partie I (scénario 1 retenu) ; la lecture directe de la figure n'étant pas possible, la conclusion est présentée comme justifiée par les critères, pas comme une lecture de valeurs |
| Q24–Q25 | Figure 13 (courbe) | Tableau 1 entièrement lisible en texte → calculs exacts (0,966 mm, 0,510 mm) ; la figure 13 n'est citée que pour la forme de la convergence |

Aucune valeur numérique provenant d'une figure illisible n'a été inventée.

## Erreurs et points de vigilance relevés à la relecture

| Question | Nature | Gravité | Correction apportée |
|---|---|---|---|
| Q6 | Ambiguïté de l'énoncé : « abscisses des points » vs indices | mineure | Les deux sont donnés : la fonction renvoie `[bn*Delta_x, bp*Delta_x]` (abscisses) et le commentaire précise que les indices retenus sont n et p |
| Q5 | Signe de la distance algébrique (pièce 2 au-dessus) | mineure | Convention explicitée (d = h2 − h1, collision si d < 0) et piège signalé dans le guide |
| Q12 | Parcours de T pendant modification | mineure | On repère d'abord le triangle contenant k, on insère, puis on applique `checkedge` aux trois derniers triangles ; piège documenté dans le guide |
| Q18 | `nb = len(M)` dans `resolution` (matrice globale au lieu de R) | mineure | Signalé : inoffensif car R est n×n comme M, mais `len(R)` serait plus propre |
| Q22 | Convention d'indexation de U (u_0 = 0 éliminé ou non) | mineure | Les deux conventions sont indiquées (somme sur k avec U[k], ou k de 1 à n avec U[k−1]) |
| Q19 (guide) | Coquille de langue (« preguntar ») dans un bloc méthode | mineure | Corrigée en « il faut savoir justifier ce choix » |
| Q9 | Risque de confusion entre les trois propositions | nulle | Justification explicite de l'échec des propositions 1 (doublons) et 3 (test positionnel) |
| Toutes | Exécution des codes Python | — | Non exécutée (session sans shell) ; vérification par inspection uniquement — à signaler au lecteur |

Aucune erreur majeure (contre-sens physique/mathématique, résultat faux déduit du texte) n'a été relevée. Les résultats numériques issus du texte (Q24 : 0,966 mm et 0,510 mm ; Q16 : C = n/L, α = 2 ; Q15 : 2n/L, n/L, −n/L) ont été re-calculés à la main.

## Choix rédactionnels assumés

- **Posage optimal (Q6)** : critère de non-collision pris au sens large (dmin ≥ 0, les points de contact étant à distance nulle), conformément à l'esprit de la définition de l'énoncé (« positif » lu comme « non négatif » aux points de contact).
- **Q23** : scénario 1 retenu, justifié par les deux règles du posage optimal ; la figure 12 étant une image, la conclusion est présentée comme un choix raisonné, pas comme une lecture de la figure.
- **Q25** : le « seuil de 5 000 éléments » est justifié par la géométrie spécifique de la portière (grand évidement de la baie vitrée + points de liaison), seule lecture géométriquement défendable du texte ; le tableau 1 (4 957 nœuds / 2 266 triangles) ancre le seuil en nombre de nœuds/éléments.
- **Schémas** : aucun SVG publié ; les schémas de posage et de triangulation sont décrits en texte et en blocs de code, conformément à la règle « figures illisibles → méthode, pas d'invention ».

## Vérifications de forme (contrat du lot)

- En-têtes exacts : `# CCINP PSI — Informatique 2022 · Corrigé` (brut), `# CCINP PSI — Informatique 2022 · Corrigé guidé` (guide), suivis de la ligne d'avertissement en italique et de la signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée`.
- Sections `## Présentation du sujet` et `## Bilan` présentes dans le brut **et** le guide ; parties en `## Partie …` ; questions en `### Q<n>` suivies de `#### Solution` (25 questions dans chaque fichier).
- Guide : au moins un bloc `> [!INDICATION]` avant chaque `#### Solution` (25/25), rappels de cours en tête de partie et compléments de cours en fin de partie ; blocs `[!METHODE]` / `[!PIEGE]` ajoutés quand ils apportent quelque chose. Aucun bloc d'encadré pédagogique dans le brut.
- Taille : brut 17 281 octets, guide 32 801 octets → ratio ≈ 1,90 (≥ 1,2 requis).
- LaTeX : pas d'environnement `align`, pas de macro `newcommand`, pas de package de dessin vectoriel ; matrices en `pmatrix` (Q16) et `cases` (Q14, Q15) ; blocs `$$…$$` par paires, **une relation par ligne** dans chaque bloc ; pas de `\quad`/virgule enchaînant plusieurs relations sur une ligne.
- Aucun caractère de contrôle (pas de retour chariot, tabulation, saut de page) ; UTF-8, français soigné, sans emoji.
- Fichiers écrits : exactement trois, dans `data/generated/corriges/_lot/ccinp_psi_informatique_2022/` (`corrige-brut_…`, `corrige-guide_…`, `revue_…`) ; pas de `meta.json`.
