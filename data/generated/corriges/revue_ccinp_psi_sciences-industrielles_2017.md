# Revue — CCINP PSI Sciences industrielles 2017 (corrigé IA)

Relecture des deux corrigés produits (`corrige-brut_…`, `corrige-guide_…`) pour le sujet
`data/sources/annales/ccinp_psi_sciences-industrielles_2017/sujet.txt` (PSISI08, session 2017,
« Commande générique d'ouvrants pilotés automobiles », lève-vitre Peugeot 308).

## Source et limites de l'extraction

- Le sujet a été lu **en entier** (949 lignes). C'est une extraction texte **sans OCR** : les
  figures, diagrammes SysML (figures 3, 4, 9), schémas (figures 6, 7, 8, 13, 14, 18, 19, 20),
  courbes de simulation (figures 11, 12, 17) et les documents réponse (DR1 à DR5, annexes VI.1
  et VI.2) sont des **images sans texte**.
- Conséquence appliquée partout dans les deux corrigés : pour chaque question appuyée sur une
  image, la **méthode est donnée** et la **réponse déductible du texte** est indiquée ; aucune
  valeur purement graphique n'est inventée. Les lectures graphiques sont signalées comme
  indicatives.

## Questions concernées par une figure illisible et traitement retenu

| Question | Document image | Traitement retenu |
|---|---|---|
| Q1 | BDD figure 4, DR1 | Noms des constituants déduits du texte (nomenclature annexe VI.1, figure 19) et du squelette du DR1 ; chaîne d'énergie/information complétée |
| Q5 | graphe figure 7, épure DR2 | Schéma cinématique décrit en texte (2 cylindres/plan en A, B + glissière en C) |
| Q8, Q9 | BDD figure 9, figure 8 | Comparaison synthétique déduite du texte (chaînes identiques, guidage 3 rails/3 chariots à galets) |
| Q12, Q13 | DR3, palette VI.2 | Position des blocs décrite (sommateur d'efforts, bloc raideur k) |
| Q14 | courbes figure 11 | Méthode (lecture du temps d'atteinte de 0,45 m) + valeurs indicatives signalées (≈ 2,5 s / 3–3,5 s / ≈ 4 s) |
| Q15 | courbes figure 12 | Méthode (seuil 50 N de l'exigence 6.2) + instant indicatif t ≈ 3,9 s ; comparaison variation de courant / pic de démarrage ; conclusion qualitative |
| Q22, Q23 | diagramme d'état figure 14, DR4 | Conditions de transition nommées (fin course haut, alarme) ; chronogramme décrit en créneaux texte |
| Q29 | DR5 | Bode asymptotique calculé analytiquement à partir de Hr(p) fournie dans le texte |
| Q32 | courbes figure 17 | Instant d'apparition de l'obstacle lu indicativement (t ≈ 5 s, zoom 5–5,2 s) ; principe de détection sur seuil de Cobs |

## Vérifications numériques refaites

- Q2 : $r = D/(2Z) = 41{,}5/106 = 0{,}3915$ mm·rad⁻¹ ≈ 0,39 mm·rad⁻¹ — **cohérent avec la valeur imposée par l'énoncé** (bon signe de cohérence interne).
- Q3 : $N = 450/(0{,}39\times2\pi) = 183{,}6$ tours ≈ 184 tours.
- Q4 : $t = 183{,}6/4000$ min $= 2{,}75$ s < 5 s → exigence 4.1 vérifiée.
- Q6 : $h = (4+4+5) - 6 = 7$.
- Q10 : $f p L = 0{,}5\times25\times0{,}776 = 9{,}7$ N.
- Q11 : $F_{max} = fp(L+2H) = 12{,}5\times1{,}676 = 20{,}95$ N ; pente $(20{,}95-9{,}7)/4 = 2{,}81$ N/s (hypothèse : contact latéral nul en début de course, total en fin, cohérent avec course 45 cm = H = 450 mm).
- Q17 : $\Delta x = 2\pi r/8 = 0{,}306$ mm ≈ 0,31 mm.
- Q18 : $x = 50/20 = 2{,}5$ mm → $\theta = 6{,}41$ rad → 1,02 tour → ≈ 8 impulsions.
- Q19 : $T_{imp} = (\pi/4)/300 = 2{,}62$ ms → $N_{moy} = 3{,}82$.
- Q20 : 3 impulsions → 2 250 tr/min ; 4 impulsions → 3 000 tr/min (nominal 300 rad/s = 2 865 tr/min).
- Q24 : $J = J_m + mr^2$ par TEC (théorème de König sur l'ensemble {rotor + vitre}).
- Q26 : $C(p) = \frac{kK_{capt}}{R}C_{corr}(p)$ (chaîne directe du schéma équivalent, comparaison en rad/s).
- Q27 : $H_c = 1/(1+MC)$, $H_r = M/(1+MC)$.
- Q28 : $H_r(0) = 0$ car le PI a un pôle en 0 → $\varepsilon_0 = 0$ (rejet d'une perturbation en échelon).
- Q29 : coupures $\omega_1 = 1/1{,}34 = 0{,}746$ rad/s et $\omega_2 = 1/0{,}004 = 250$ rad/s ; plateau de gain $20\log_{10}(2{,}2\times0{,}746) \approx 4{,}3$ dB ; pentes +20 / 0 / −20 dB/déc ; phase +90° → 0° → −90°.
- Q30 : à haute fréquence, $H_r \approx 2{,}2/(1{,}34\times0{,}004)\times1/p \approx 410/p$, cohérent avec $K/\tau = 53{,}5/0{,}13 \approx 412$ ; d'où $C_{obs} \approx \frac{\tau}{K}p(\varepsilon-\varepsilon_0)$. **Vérification croisée** : la forme factorisée $H_r(p) = \frac{2{,}2p}{(1+1{,}34p)(1+0{,}004p)}$ redonnée par l'énoncé pour $K_p = 0{,}6$ et $\tau_i = 10\tau$ est bien celle qu'on retrouve en développant $M/(1+MC)$ avec $M = 53{,}5/(1+0{,}13p)$ et $C = K_p(1+\tau_i p)/(\tau_i p)$ (constante 2,17 ≈ 2,2, $\tau_1 \approx 1{,}34$ s, $\tau_2 \approx 0{,}004$ s) : cohérence interne confirmée.

## Points de vigilance / limites signalées dans les corrigés

- Q14, Q15, Q32 : valeurs de lecture graphique sur des images non OCRisées, données à titre
  indicatif ; la méthode et la conclusion qualitative sont certaines.
- Q5, Q12, Q13, Q23 : schémas (DR2, DR3, DR4) décrits en texte faute d'image lisible ; la
  structure (blocs, sommateurs, créneaux) est déduite du texte de l'énoncé.
- Q25 : la f.c.e.m. $k\omega_m$ est prise en compte via l'amortissement équivalent $k^2/R$ dans
  $M(p) = 1/(Jp+f_v+k^2/R)$ ; l'énoncé fournit ensuite la forme réduite $M(p) = K/(1+\tau p)$.
- Q6 : comptage classique cylindre/plan = 4 contraintes, glissière = 5 → h = 7.
- Q11 : le sens de variation (croissant) suppose que le contact latéral est nul en début de
  manœuvre et total en fin (cohérent avec course = H) ; les valeurs min/max sont inchangées si le
  sens est inversé.

## Erreurs trouvées et corrections apportées

- Aucune erreur majeure relevée. Corrections mineures de mise en forme lors de la relecture :
  uniformisation des blocs `$$…$$` (une relation par bloc), remplacement des environnements de
  matrices par `pmatrix`, vérification de l'appariement des `$$`.

## Conformité formelle (contrat docs/CORRIGES.md)

- En-têtes exacts (`· Corrigé` / `· Corrigé guidé`), avertissement non officiel, signature
  `**Rédaction** · mistral-large-4 high · vitesse non renseignée`.
- Sections `## Présentation du sujet` et `## Bilan` présentes dans le brut et le guide.
- Gabarit à questions : `### Q1` … `### Q33` (numérotation exacte du sujet), chacune suivie de
  `#### Solution` dans le brut et le guide ; titres de parties en `##`.
- Guide : `> [!INDICATION]` avant chaque solution, rappels de cours par partie et compléments de
  cours ; taille du guide ≈ 1,2× celle du brut (brut ≈ 26,2 ko, guide ≈ 33 ko).
- LaTeX : pas de `\begin{align}`, `\newcommand`, TikZ ; pas de matrice hors `pmatrix` ; `$$` par
  paires ; une relation par ligne de bloc ; aucun caractère de contrôle (vérifié par lecture
  byte à byte des trois fichiers).
- Trois fichiers écrits dans `data/generated/corriges/_lot/ccinp_psi_sciences-industrielles_2017/`
  (`corrige-brut_…`, `corrige-guide_…`, `revue_…`) ; **pas de meta.json**, conformément à la demande.
