# Revue — Bac technologique STL, Physique-Chimie et Mathématiques (septembre) 2024

Relecture du corrigé (`corrige-brut` et `corrige-guide`) contre le sujet
`data/sources/annales/bac-technologique_stl_mathematiques-septembre_2024/sujet.txt`, lu en entier.
Aucun rapport de jury disponible pour cette épreuve : aucune citation de jury n'est donc portée.

## Couverture

33 questions au total, toutes traitées dans les deux corrigés, dans la numérotation exacte du
sujet (les quatre exercices renumérotent depuis 1) :

| Exercice | Questions | Traitées |
|---|---|---|
| Exercice 1 — Le pentaoxyde de diazote (5 points) | 1–11 | 11/11 |
| Exercice 2 — Vitesse de sédimentation d'une hématie (6 points) | 1–9 | 9/9 |
| Exercice 3 — Questions indépendantes (4 points) | 1–4 | 4/4 |
| Exercice 4 — Les éthylotests (5 points) | 1–9 | 9/9 |

## Vérifications numériques refaites

- Ex1 Q1 : $M(\mathrm{N_2O_5}) = 108$ g·mol⁻¹ ; $4{,}4/108 = 40{,}74$ mmol dans 1,0 L → 41 mmol·L⁻¹, conforme à l'énoncé.
- Ex1 Q8 : $\ln(41/20{,}5) = \ln 2 = 0{,}6931$ ; $\ln(20{,}5) = 3{,}020$ ; $t$ graphique $\approx 11$ min.
- Ex1 Q10 : $0{,}693/0{,}063 = 11{,}0$ min.
- Ex2 Q6 : numérateur $4\pi \times 8{,}0\times10^{-18} \times 9{,}8 \times 240 = 2{,}36\times10^{-13}$ ;
  dénominateur $1{,}47\times10^{-7}$ ; quotient $1{,}61\times10^{-6}$ → **1,6×10⁻⁶ m·s⁻¹** à deux
  chiffres significatifs, cohérent avec la valeur $2\times10^{-6}$ fournie pour la suite.
- Ex2 Q7 : $2\times10^{-6} \times 3600 = 7{,}2\times10^{-3}$ m = 7,2 mm.
- Ex3 Q2 : $e^7 = 1096{,}63$ ; $(e^7-1)/2 \approx 547{,}8$, dans $]{-1/2}\,;+\infty[$.
- Ex3 Q4 : $F(1) - F(0) = 8 - 0 = 8$ ; vérifié en primitive directe $\int_0^1 (3x^2+7)dx = 1+7$.
- Ex4 Q7 : $2{,}5\times10^{-4}/46{,}0 = 5{,}43\times10^{-6}$ mol.
- Ex4 Q8 : $\frac{2}{3}\times 5{,}43\times10^{-6} = 3{,}62\times10^{-6}$ mol → 3,6×10⁻⁶, conforme à la
  valeur imposée par l'énoncé.
- Ex4 Q9 : $3{,}6\times10^{-6}\times294 = 1{,}06\times10^{-3}$ g ≈ 1,1 mg.
- Ex4 Q6 : charges de la demi-équation ($-2 + 14 - 6 = +6 = 2\times(+3)$) et cohérence avec
  l'équation globale (2 dichromates × 6 e⁻ = 3 éthanols × 4 e⁻ = 12 e⁻) : équilibrée.

## Conformité à la doctrine et au gabarit

- En-tête, avertissement et signature conformes aux consignes du lot (`Corrigé` / `Corrigé guidé`,
  mention non officielle, ligne `**Rédaction** · DeepSeek V4.1 Flash via Fireworks Nexus high ·
  vitesse standard`) ; sections `## Présentation du sujet` et `## Bilan` présentes dans les deux
  fichiers.
- Gabarit à questions (`### Q<n>` puis `#### Solution`) ; aucune épreuve rédactionnelle dans ce
  sujet, pas de gabarit dissertation/synthèse.
- Zéro encadré pédagogique dans le brut ; indications graduées (1 à 2 par question), blocs
  `[!METHODE]` et `[!PIEGE]` non systématiques dans le guidé ; aucun bloc `[!JURY]` (pas de
  rapport de jury de référence : on n'invente pas d'attribution).
- Outils au programme de la spécialité STL uniquement (équation différentielle $y'+ky=0$ avec sa
  solution exponentielle, logarithme népérien, primitives et intégrale, seconde loi de Newton,
  poussée d'Archimède, oxydoréduction) : aucun outil hors programme utilisé.
- Taille : le guidé dépasse 1,2 fois la taille du brut.
- Formules : une relation par ligne de bloc `$$…$$`, pas de `\begin{align}`, `\newcommand` ni
  TikZ, pas de matrice, `$$` par paires, aucun caractère de contrôle.

## Erreurs trouvées et corrigées lors de la relecture

- (mineure, corrigée) Ex3 Q2 : coquille de frappe `+8\infty` dans l'intervalle, réécrite en
  `+\infty`.
- (mineure, corrigée) Ex1 Q11 : la première version mentionnait une « valeur $\ln(2)/k$ calculée
  à la question 8 » sans préciser qu'il s'agit du calcul $\ln(41/20{,}5) = \ln 2$ ; reformulé.

Aucune erreur bloquante ni erreur majeure de fond détectée : les résultats numériques imposés
par l'énoncé (41 mmol·L⁻¹, $k \approx 0{,}063$ min⁻¹, $n_2 = 3{,}6\times10^{-6}$ mol) sont
retrouvés ; les équations de demi-réaction et l'équilibre des forces sont vérifiés.

## Limites de la source (figures illisibles dans le texte extrait)

Trois documents du sujet sont des images sans texte lisible dans `sujet.txt` :

1. **Figure des points expérimentaux (page 2, Ex1)** — les valeurs des points ne sont pas
   lisibles. Q2 est traitée par la forme qualitative attendue (non-alignement, décroissance qui
   s'aplatit), description cohérente avec la suite du sujet (ordre 1 retenu) ; méthode donnée.
2. **Document réponse DR1 (page 9, Ex1)** — la droite de régression et les points $\ln[\mathrm{N_2O_5}]$ ne sont pas lisibles. Q5 (alignement) et Q8 (lecture graphique, traces à
   laisser) donnent la méthode ; Q6 donne la valeur déductible : la pente vaut $-k$, et $k \approx
   0{,}063$ min⁻¹ est fournie par l'énoncé à la question suivante, d'où la pente $\approx -0{,}063$
   (cohérente avec l'ordonnée $\ln 41 \approx 3{,}71$ et les graduations de l'axe, de 0 à 4). La
   limite est signalée dans les deux corrigés (présentation, Q6 et bilan).
3. **Schéma de l'alcootest (page 8, Ex4)** — photo d'illustration (trait témoin, cristaux jaunes,
   extrémité de soufflage) ; Q5 s'appuie sur les couleurs déjà données dans le texte de l'énoncé,
   aucune donnée chiffrée n'en dépend.

Rien n'a été inventé pour compenser ces illisibilités : chaque réponse appuyée sur une image est
déductible du texte du sujet ou des valeurs imposées par les questions suivantes, et la méthode
de lecture est donnée pour être refaite sur le document original.
