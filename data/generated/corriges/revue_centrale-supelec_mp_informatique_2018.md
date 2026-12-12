# Centrale-Supélec MP — Informatique 2018 · Revue

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 high · vitesse non renseignée

## Périmètre

Relecture des deux corrigés produits pour l'épreuve d'informatique (option informatique) du concours Centrale-Supélec MP 2018, sujet « Étude du jeu Ricochet Robots » (29 questions, 4 parties, langage Caml) :

- `corrige-brut_centrale-supelec_mp_informatique_2018.md` (20,3 Ko) ;
- `corrige-guide_centrale-supelec_mp_informatique_2018.md` (34,4 Ko, soit ≈ 1,7 fois le brut, au-dessus du seuil de 1,2 exigé).

Aucun `meta.json` n'a été écrit (hors périmètre demandé). Aucun code n'a été exécuté (relecture seule).

## Conformité formelle (check-list vérifiée à la relecture)

- En-têtes exacts : `# Centrale-Supélec MP — Informatique 2018 · Corrigé` (brut) et `· Corrigé guidé` (guide), suivis de la ligne d'avertissement en italique puis de la signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée`.
- Sections `## Présentation du sujet` et `## Bilan` présentes dans le brut **et** dans le guide.
- Épreuve à questions : `### Q1` … `### Q29` dans l'ordre, chacune suivie de `#### Solution`, dans les deux fichiers ; aucune question sautée (29/29).
- Dans le guide uniquement : 1 à 3 blocs `> [!INDICATION]` gradués **avant** chaque `#### Solution` ; blocs `> [!METHODE]` / `> [!PIEGE]` ajoutés seulement quand ils apportent quelque chose ; rappels/compléments de cours à chaque partie ; aucun bloc d'encadré pédagogique dans le brut.
- LaTeX : aucun `\begin{align}`, aucun `\newcommand`, aucun TikZ ; aucune matrice LaTeX n'a été nécessaire (les « matrices » du sujet sont des tableaux Caml rendus en blocs de code) ; pas de `pmatrix` donc, et aucun usage non conforme. Blocs `$$…$$` par paires, **une relation par ligne de bloc** (pas de relations multiples séparées par virgule ou `\quad` sur une même ligne). Aucun caractère de contrôle (indentation en espaces, y compris dans les blocs `ocaml`).
- Code en blocs ` ```ocaml `, dans le langage imposé ; complexité donnée quand le sujet la demande (Q1, Q3, Q6, Q9, Q21, Q29).

## Limites de la source (figures illisibles)

L'extraction du sujet est un texte sans OCR : les **figures 1, 2 et 4 sont illisibles** (tableaux ASCII dégradés). Aucune réponse du corrigé n'en dépend :

- la représentation Caml des obstacles du plateau est donnée **en clair** dans le texte (figure 3 : `obstacles_lignes`, `obstacles_colonnes`), ce qui fonde toute la partie I ;
- les directions ouest/est/nord/sud sont nommées dans le texte (figure 4) ;
- l'exemple de partie en 8 coups (figure 1) est illustratif et n'intervient dans aucune question.

Méthode et réponses sont donc déductibles du texte ; **rien n'a été inventé** pour compenser les figures.

## Erreurs trouvées et corrections apportées

| Question | Nature | Gravité | Correction / décision retenue |
|---|---|---|---|
| Q2 | Ambiguïté de convention (lignes vs colonnes pour les deux tableaux d'obstacles) | mineure | Convention explicitée dès la solution : `obstacles_lignes.(a)` = obstacles **verticaux** de la ligne $a$, `obstacles_colonnes.(b)` = obstacles **horizontaux** de la colonne $b$, conformément à l'énoncé (« le premier contient les obstacles verticaux sur chacune des lignes »). |
| Q11 | Comportement si la clé est absente non précisé par l'énoncé | mineure | Choix signalé dans la solution : levée d'une exception (`raise Not_found`). |
| Q19 | Oubli classique de la clé elle-même dans le compte de l'alvéole | mineure | Espérance explicitée : $1 + (n-1)/w$, avec piège signalé dans le guide. |
| Q23 | Erreur classique : compter des arrangements au lieu de combinaisons | majeure (évitée) | La liste `autres_robots` étant triée, on compte $N^2 \binom{N^2-1}{p-1}$ et non un produit de $p$ termes ; 699 170 560 pour $N=16$, $p=4$. Piège documenté dans le guide. |
| Q24 | Oubli du re-tri de `autres_robots` après déplacement d'un autre robot (clé de hachage non canonique) | mineure | `tri_insertion` appliqué dans `sommets_accessibles` ; piège documenté. |
| Q25 | Coquille de l'algorithme 1 de l'énoncé (`b_s0 <- vrai` écrit avant l'initialisation des `b_s` à faux) | mineure | Lecture retenue (initialisation à faux, puis `b_s0 <- vrai`), notée dans la solution. |
| III.A (Q12) | Coquille de l'énoncé : « $0 \le a_i, b_i < N-1$ » | mineure | Lu « $< N$ » (cohérent avec le reste du sujet) ; noté dans la solution ; sans effet sur le code. |
| Q1 | Précondition $n \ge 2$ implicite | mineure | L'hypothèse $a <$ dernier élément exige au moins deux éléments ; signalé en revue seulement. |
| Q6 | Formulation de la complexité de l'énumération brute | mineure | $O(16^k)$ pour 4 robots ($O((4p)^k)$ en général), somme géométrique $\sum_{i=0}^k 16^i$ explicitée. |

Bilan de la relecture : **0 erreur majeure restante**, erreurs mineures ci-dessus corrigées ou rendues explicites, **29/29 questions traitées** dans la numérotation exacte du sujet.

## Points laissés au lecteur

- Les preuves d'espérance (Q18–Q19) supposent, comme l'énoncé, un calcul du haché en temps constant et l'indépendance des hachés (hachage uniforme simple).
- Q21 : la complexité $O(n + w + w_2)$ tient à l'allocation du nouveau tableau ($w_2$), au parcours des $w$ anciennes alvéoles et aux $n$ réinsertions à haché constant.
- Q22 : le facteur de remplissage est maintenu $\le 1$ environ après redimensionnement (taille $> 3w$ → largeur $3w$) ; le coût amorti $O(p)$ d'une série de $p$ ajouts est admis par l'énoncé, non redémontré.
- Aucune valeur numérique ne provient d'une figure illisible ; le seul calcul numérique du sujet (Q23) repose sur des données textuelles ($p = 4$, $N = 16$).
