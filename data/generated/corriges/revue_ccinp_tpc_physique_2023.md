# Revue — CCINP TPC — Physique 2023

**Périmètre.** Session de production pour le slug `ccinp_tpc_physique_2023` : corrigé brut,
corrigé guidé et présente revue. Outils disponibles : lecture et écriture de fichiers uniquement
(pas de shell, aucune exécution). Aucun rapport de jury ni aucune copie antérieure à réviser n'ont
été fournis pour cette épreuve.

**Source examinée.**

- `data/sources/annales/ccinp_tpc_physique_2023/sujet.txt` : extraction texte complète du sujet
  (19 pages, épreuve TPC2P, session 2023, durée 4 h, calculatrices autorisées). Le texte de
  l'énoncé est complet : **54 questions** (Q1–Q54) réparties en deux problèmes indépendants —
  Problème 1 « Des oiseaux haut en couleur » (Partie I : couleurs structurales, Q1–Q20 ;
  Partie II : couleurs pigmentaires, Q21–Q32) et Problème 2 « Suspension de voiture »
  (introduction Q33–Q34, Partie I suspension passive Q35–Q44, Partie II origine de la force
  d'amortissement Q45–Q50, Partie III suspension active Q51–Q54). Données textuelles lisibles :
  tableau des longueurs d'onde des couleurs, f1' = 1,2 cm, f2' = 2,0 cm, Δ = 16 cm, ε = 1',
  a = 0,56 μm, angles 45° et 90° de la figure 7, grandissement ×6000 de la photo 7, épaisseur
  corrigée L_cor = 1,8 nm, distance C–C = 0,14 nm, h = 6,6×10⁻³⁴ J·s, m_e = 9,1×10⁻³¹ kg,
  1 cal = 4,18 J, données de Q20 (10 kcal/jour, 10⁻⁵, Γ = 0,01×10⁻³ N·m), données du problème 2
  (masse M, 4 amortisseurs, k, ℓ0, h, r1, r2, η, n, i).
- `data/sources/annales/ccinp_tpc_physique_2023/sujet.pdf` : présent mais non lisible en lecture
  de fichiers seule (binaire) ; la couche de texte (`sujet.txt`) est utilisée.
- **Figures illisibles** : toutes les photos et tous les schémas (photos 1–8, figures 1–19) sont
  des images sans texte extrait. Seules les questions dont la réponse dépend d'une **mesure sur
  image** sont affectées : **Q9** (distance entre crochets sur la photo 3), **Q19** (épaisseur d'une
  microlamelle sur la photo 7, ×6000), et dans une moindre mesure **Q43–Q44** (lecture des courbes
  de résonance de la figure 16) et **Q52** (schéma des lignes de champ). Pour ces questions, la
  méthode est donnée, la réponse déductible du texte est indiquée, et **aucune valeur de lecture
  n'a été inventée**.

**Règles appliquées pour les figures illisibles (« n'invente rien »).**

- Q9 : méthode (mesure à la règle sur la photo + conversion par l'échelle) ; la valeur numérique
  n'est pas déductible du texte. Q10 exprime les deux seuils numériques (73 μm à l'œil nu à
  25 cm ; 0,44 μm au microscope) et la conclusion conditionnelle à la mesure de Q9 ; la part
  certaine — le microscope résout les crochets dès ~0,44 μm — est donnée sans condition.
- Q19 : méthode (épaisseur mesurée / 6000) ; pas de valeur numérique. Q20 (résolution de
  problème) est rédigée en conséquence : la partie énergétique/mécanique est chiffrée
  (E = 10⁻⁵ × 4,18×10⁴ J ≈ 0,42 J ; Γ = 10⁻⁵ N·m ; P = ΓΩ), la partie optique reste
  paramétrée par e (Q19) et λ_R, λ_B ; le temps de passage rouge → bleu est estimé à ~10⁻⁵ s
  avec la puissance métabolique moyenne (~0,48 W), et la conclusion « fraction de seconde » est
  robuste à ce choix.
- Q43–Q44 : caractérisation textuelle des axes et du classement des courbes (pic d'autant plus
  bas et haut que m est grande, car ω0 = √(k/m) et amplitude de résonance ~ √m).
- Q52 : description textuelle des zones de fort gradient (extrémités de la bobine, passage
  bobine → canal).

**Vérifications de forme effectuées sur les trois fichiers produits.**

- En-têtes exacts : `# CCINP TPC — Physique 2023 · Corrigé` (brut) et
  `# CCINP TPC — Physique 2023 · Corrigé guidé` (guide), suivis de
  `*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*` puis de
  `**Rédaction** · mistral-large-4 high · vitesse non renseignée`.
- Sections `## Présentation du sujet` et `## Bilan` présentes dans le brut et dans le guidé ;
  titres de parties `## Problème 1 — Partie I : …` etc. reprenant la structure du sujet.
- Épreuve à questions : chaque question est un `### Q<n>` (Q1 à Q54, aucune sautée) suivi d'un
  `#### Solution` dans le brut ; dans le guidé, chaque `#### Solution` est précédée d'au moins un
  encadré `> [!INDICATION]` (indications graduées, sans le résultat), avec des blocs
  `> [!METHODE]` / `> [!PIEGE]` et des rappels de cours (introductions de partie et
  « Compléments de cours »).
- Corrigé guidé plus long que le brut : 38 322 octets contre 28 323, rapport ≈ 1,35
  (minimum requis : 1,2).
- LaTeX : blocs `$$…$$` par paires, une seule relation par bloc, aucune commande interdite
  (`\begin{align}` nu, `\newcommand`, TikZ, pas de `\begin{Bmatrix}` — aucune matrice requise),
  aucun caractère de contrôle, aucun emoji. Un schéma de tracé de rayons (Q2) en bloc ` ```text `.
- Exactement trois fichiers écrits dans
  `data/generated/corriges/_lot/ccinp_tpc_physique_2023/` (brut, guidé, revue), **sans**
  `meta.json`, conformément à la consigne.

**Vérifications de fond (recalculs indépendants).**

- Q7 : G_C = 0,25 × 0,16 / (1,2×10⁻² × 2,0×10⁻²) = 0,04 / 2,4×10⁻⁴ = 166,7 ≈ 167, conforme.
- Q8 : ε = 1' = π/10800 = 2,9089×10⁻⁴ rad ; α_m = 2,9089×10⁻⁴/166,7 = 1,75×10⁻⁶ rad, conforme.
- Q10 : seuils ε·d_m = 7,27×10⁻⁵ m ≈ 73 μm ; ε·d_m/G_C ≈ 0,44 μm, conformes.
- Q17 : λ_A = 0,56×sin45° = 0,396 μm = 396 nm (violet, 380–450) ; λ_B = 0,56 μm = 560 nm
  (vert, 500–580) ; a/2 = 280 nm < 380 nm justifie de ne garder que k = ±1, conforme.
- Q22 : 22 carbones conjugués → 21 intervalles ; L = 2,94 nm, conforme.
- Q30–Q31 : λ = 8m_ecL²/(23h) ; avec L = 2,94 nm : 1,24×10⁻⁶ m ≈ 1,2 μm (IR, non cohérent
  avec la figure 9 — c'est le point de la question), conforme.
- Q32 : avec L_cor = 1,8 nm : λ_cor = 8×9,1×10⁻³¹×3,0×10⁸×(1,8×10⁻⁹)²/(23×6,6×10⁻³⁴)
  = 4,66×10⁻⁷ m ≈ 470 nm (bleu, cohérent) ; couleur perçue = complémentaire (orange-rouge), conforme.
- Q40 : ω0 = √(k/m), Q = √(km)/h par identification, conforme. Q41 : Q = 1/2 → k_c = h²/(4m), conforme.
  Q42 : Q > 1/2 ⟺ m > h²/(4k), conforme. Q39 : Ω0 = √(4k/M) = ω0, conforme.
- Q48–Q50 : dv_f/dr = −ΔP r/(2ηL) ; Fv = ΔP·π(r2²−r1²) ez = −h2 v ez avec
  h2 = π(r2²−r1²)/|α| ; Fp = −h1 v ez avec h1 = −S/α, α < 0, conformes.
- Q53 : conservation du flux : B_c π(r2²−r1²) = B_int π r1² → B_c = r1²B_int/(r2²−r1²), conforme.
- Q20 : E_j = 10 kcal = 4,18×10⁴ J ; E = 10⁻⁵ E_j = 0,418 J ; Γ = 10⁻⁵ N·m ;
  P = ΓΩ ; Δt = Δi/Ω ; avec P ≈ 0,48 W, Ω ≈ 4,8×10⁴ rad/s, Δi ~ 0,5 rad → Δt ~ 10⁻⁵ s, conforme.

**Compteurs** — anomalies relevées et traitement :

erreurs_majeures: 0
erreurs_mineures: 0
questions_non_traitees_source: 0 (les 54 questions sont traitées dans le brut et le guidé)

**Incertitudes.**

- Photos 3 et 7 (Q9, Q19) : mesures d'échelle impossibles depuis la couche texte ; méthode donnée,
  aucune valeur inventée. Q20 dépend de e (Q19) pour la partie optique ; la partie
  énergétique/mécanique est chiffrée et la conclusion (changement en une fraction de seconde) est
  indépendante de e à l'ordre de grandeur.
- Figure 16 (Q43–Q44) : axes et classement des courbes déduits de la théorie de la résonance
  (ω0 = √(k/m), amplitude ~ √m) ; la lecture directe des courbes n'est pas possible depuis le texte.
- Figure 7 (Q17) : les angles 45° et 90° sont lus dans le texte ; l'affectation A ↔ 45° et
  B ↔ 90° suit l'ordre de la figure (A à 45°, B à 90°). Si la figure affectait les angles en sens
  inverse, les couleurs de A et B seraient échangées (vert ↔ violet).
- Q2 et Q52 : schémas décrits en texte (bloc ` ```text ` pour Q2) à défaut d'image lisible.
- La molécule de β-carotène (Q21–Q22) : le nombre de 11 doubles liaisons C=C et la chaîne conjuguée
  de 22 carbones sont la structure standard de la β-carotène C₄₀H₅₆ (figure 10, image) ; le décompte
  N = 22 électrons π et L = 21 × 0,14 nm en découlent.
