# Mines-Ponts MP — Informatique 2017 · Revue du corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 high · vitesse non renseignée

Relecture du corrigé produit à partir de `data/sources/annales/mines-ponts_mp_informatique_2017/sujet.txt` (extraction texte du PDF `sujet.pdf`, membre `2017/MP-2017/Info MP-2017.pdf` de l'archive officielle de la session 2017).

## Nature de la source et décodage

Le fichier `sujet.txt` est une extraction PDF dont plusieurs glyphes sont perdus ou remplacés par des blancs ou des caractères de contrôle :

- **Lettres grecques perdues** : les paramètres de $L(\,\cdot\,,\cdot\,)$ et les indices des automates $\mathcal{A}_{\cdot}$ apparaissent comme des blancs (« Soient … et deux entiers », « L( , ) », « Automate A »). Décodage retenu, cohérent avec la suite de l'énoncé : $L(\alpha,\beta)$, $\mathcal{A}_\alpha$ (Q2), $\mathcal{A}_\beta$ (Q3), $\mathcal{A}_\gamma$ (résultat de la déterminisation de Q4) — l'énoncé dit en effet « les automates $\mathcal{A}_\alpha$ et $\mathcal{A}_\gamma$ sont de la forme F, mais non $\mathcal{A}_\beta$ ».
- **Symboles mathématiques perdus** : $\cup$ (union) entre les $L(\cdot,\cdot)$ de Q3, Q5, Q7, Q8 ; les délimiteurs de partie entière $\lfloor\ \rfloor$ / $\lceil\ \rceil$ autour de $\log_2 n$ (Q13 : « au moins … log 2 n », Q16 : « au plus 2 log 2 n ») ; les signes $\ge$ dans « n ≥ 0 » (Q11, Q12). Décodage retenu : Q13 est traité avec la borne exacte $k\ge\lceil\log_2 n\rceil\ge\lfloor\log_2 n\rfloor$ (les deux coïncident sur la famille $n=2^p$ qui atteint exactement la borne) ; Q16 avec $2\lfloor\log_2 n\rfloor$, seule lecture rendant l'égalité « atteinte pour une infinité de $n$ » vraie (famille $n=2^p-1$) ; unions écrites $\cup$.
- **Caractères de contrôle** : des `\u0003` parsèment le texte (séparateurs de questions) ; ils ne sont repris dans aucun fichier produit.
- **Incohérence de libellé** : Q5 annonce « cinq entiers » alors que l'extraction montre quatre composantes $L(\cdot,\cdot)$ dans l'union ; le corrigé ne fige pas le nombre d'entiers et donne la règle de lecture (un couple (période, rang) par état final du circuit de $\mathcal{A}_\gamma$).

## Erreurs et limites trouvées (question, nature, gravité)

| # | Question concernée | Nature | Gravité | Traitement retenu |
|---|---|---|---|---|
| 1 | Q2 | Figure de l'automate $\mathcal{A}_\alpha$ illisible (image non OCR-isée) : seuls les cinq états 0–4 alignés sont lisibles ; arc de retour et état final perdus | Majeure (contenu) | Méthode de lecture d'un lasso donnée ; réponse paramétrique $L(5-k,4)$ si l'arc va de 4 vers $k$ et le final est en 4 ; aucune valeur numérique inventée |
| 2 | Q3 | Figure de l'automate $\mathcal{A}_\beta$ illisible : disposition lisible (deux branches $0\to1\to2\to3$ et $0\to4\to5\to6$), arcs de retour et finals perdus | Majeure (contenu) | Constat de non-déterminisme (cohérent avec « non de la forme F ») ; réponse paramétrique $L(3-u,3)\cup L(6-v,6)$ ; rien d'inventé |
| 3 | Q4 | Le graphe des parties dépend des arcs de retour de la figure de $\mathcal{A}_\beta$ | Majeure (contenu) | Procédure de déterminisation donnée complètement, déroulement initial déductible de la disposition ($\{0\}\to\{1,4\}\to\{2,5\}\to\{3,6\}\to\cdots$), suite laissée paramétrique |
| 4 | Q5 | Valeurs des entiers (période du circuit de $\mathcal{A}_\gamma$, rangs des finals) sur la figure | Majeure (contenu) | Règle de lecture donnée (union de $L(\mu,\nu_i)$, se réduisant à un seul $L(\mu,\nu)$ d'après la remarque de l'énoncé) ; valeurs non lisibles non inventées |
| 5 | Q6–Q8 | « Dessiner » sans figure possible dans le texte | Mineure (forme) | Automates décrits en blocs ` ```text ` précis (états, transitions, finals), avec vérification des longueurs acceptées |
| 6 | Q13, Q16 | Délimiteurs $\lfloor\ \rfloor$/\lceil\ \rceil perdus autour de $\log_2 n$ | Mineure | Q13 : preuve de la borne exacte $\lceil\log_2 n\rceil$ (donc a fortiori $\lfloor\log_2 n\rfloor$), famille $n=2^p$ commune aux deux lectures ; Q16 : borne $2\lfloor\log_2 n\rfloor$, seule compatible avec l'égalité infinie ($n=2^p-1$) |
| 7 | Q5 (libellé) | « cinq entiers » vs quatre $L(\cdot,\cdot)$ dans l'extraction | Mineure | Nombre d'entiers non figé ; règle de lecture donnée |
| 8 | Toutes | Caractères de contrôle `\u0003` dans la source | Mineure | Supprimés ; fichiers écrits en UTF-8 propre, sans aucun caractère de contrôle |
| 9 | Q15, Q18, Q19, Q21, Q24, Q25, Q27 | Dialecte Caml (Caml Light vs OCaml) pour la création de vecteur | Mineure | `make_vect` retenu (cohérent avec `vect_length` fourni par l'énoncé) ; le guide signale `Array.make` en OCaml standard |

## Corrections apportées lors de la relecture

- Vérification des en-têtes : `# Mines-Ponts MP — Informatique 2017 · Corrigé` (brut) / `· Corrigé guidé` (guide), ligne d'avertissement en italique, signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée`, sections `## Présentation du sujet` et `## Bilan` présentes dans le brut et le guide, `### Q<n>` puis `#### Solution` pour chacune des 27 questions, blocs `> [!INDICATION]` avant chaque solution du guide.
- Uniformisation des résultats : une relation par bloc `$$…$$` (aucune ligne ne joint plusieurs relations par des virgules ou `\quad`), `$$` utilisés par paires, résultats finaux encadrés avec `\boxed{…}`.
- Vérification des interdictions de forme : pas de `\begin{align}`, pas de `\newcommand`, pas de TikZ, pas de matrice (aucune `pmatrix` nécessaire ici), pas de figure SVG (les automates sont décrits en blocs ` ```text `).
- Cohérence numérique vérifiée : suites de Q14 et Q17 recalculées à la main (15, 16, 27, 125) ; suites de Q20 ($27\to(1,2,3,6,9,18,27)$) et Q22 ($125\to$ longueur 10) vérifiées élément par élément (chaque terme somme de deux termes précédents) ; contre-exemple de Q23 ($(1,2,3,5,10,15)$, 5 multiplications) vérifié ; bornes de Q13/Q16 vérifiées sur $n=14,15,2^p,2^p-1$.
- Aucun résultat hors programme utilisé : seuls les définitions et résultats de l'énoncé (forme F, lemme de rationalité rappelé en préambule, récurrence de `par_division`) et le programme de la filière (automates, complexité, Caml) sont mobilisés.
- Contrôle de taille : brut ≈ 20,7 Ko, guide ≈ 30,6 Ko, soit un rapport ≈ 1,48 (≥ 1,2 demandé).
- Fichiers produits : exactement trois, dans `data/generated/corriges/_lot/mines-ponts_mp_informatique_2017/` (`corrige-brut_mines-ponts_mp_informatique_2017.md`, `corrige-guide_mines-ponts_mp_informatique_2017.md`, `revue_mines-ponts_mp_informatique_2017.md`) ; aucun `meta.json` (hors périmètre demandé).

## Points restant à vérifier manuellement (hors de portée de l'extraction texte)

- Figures des automates $\mathcal{A}_\alpha$ (Q2) et $\mathcal{A}_\beta$ (Q3) sur le PDF original : arc(s) de retour, états finals, puis graphe complet de $\mathcal{A}_\gamma$ (Q4) et entiers exacts de Q5.
- Croquis attendus en Q6–Q8 (les descriptions textuelles du corrigé sont complètes, mais le tracé exact sur copie reste à faire).
- Délimiteurs exacts (floor/ceil) autour de $\log_2 n$ en Q13 et Q16, et nombre exact d'entiers demandé en Q5, sur le PDF original.
- Jeux de tests des fonctions Caml (valeurs de retour de `par_division 14`, `binaire_inverse 101`, `par_decomposition_binaire 14`, `suite_3 3`, `suite_optimale 15`) : exemples donnés dans le corrigé, à exécuter dans un interprète Caml si l'on veut les confirmer.

## Questions non traitées

Aucune : les 27 questions (Q1 à Q27) sont traitées dans le brut et dans le guide, dans la numérotation du sujet.
