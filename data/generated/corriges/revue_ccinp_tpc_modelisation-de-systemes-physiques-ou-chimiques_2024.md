# Revue — ccinp_tpc_modelisation-de-systemes-physiques-ou-chimiques_2024

Relecture du corrigé rédigé par IA (brut + guidé) pour l'épreuve CCINP TPC « Modélisation de systèmes
physiques ou chimiques », session 2024. Pas de copie IA source dans ce lot : la revue documente ici la
lecture de la source, les vérifications refaites et les limites, conformément à `docs/CORRIGES.md`.

## 1. Sources et périmètre

- `data/sources/annales/ccinp_tpc_modelisation-de-systemes-physiques-ou-chimiques_2024/sujet.txt` : lu en
  entier — il ne contient que la **page de garde** (code TPC7MO, durée 4 h, consignes générales ; aucune
  mention « calculatrice » sur cette garde) ; le `sujet.pdf` associé (5,7 Mo) est un scan sans couche de
  texte, non OCRisé dans le dépôt.
- Texte intégral retenu : `data/sources/annales/ccinp_pc_modelisation-de-systemes-physiques-ou-chimiques_2024/sujet.txt`
  (PC7MO 2024, lu en entier, 16 pages, 3 parties indépendantes + annexe Python, Q1–Q59), épreuve
  **identique** à celle de la filière TPC : même convention que le lot 2025 de la même épreuve, fondée sur
  la constatation, en session 2019, que PCMS006 et TPCMO06 ont le même contenu page pour page. Hypothèse
  de travail retenue et signalée ici : TPC7MO 2024 = PC7MO 2024 (sujet « En voiture ! » : capteur
  pneumatique, embouteillage, batterie Li-ion). Cette identité n'est pas vérifiable page à page ici faute
  d'OCR du PDF TPC — voir §6.
- Épreuve : 4 h, **calculatrices autorisées** (mention de la page de garde PC7MO de la même épreuve),
  numpy et matplotlib supposés chargés (annexe « Quelques commandes utiles en langage Python »).

## 2. Questions traitées

Les **59 questions (Q1–Q59)** sont traitées dans l'ordre, dans la numérotation du sujet, dans le brut et
dans le guidé, en `### Q<n>` + `#### Solution` (le guidé ajoute des `> [!INDICATION]` graduées avant chaque
solution). Répartition : Partie I (Q1–Q17, acoustique dans un tube souple + traitement Python des
comptages) ; Partie II (Q18–Q37, modèle de poursuite, Euler, équation de transport) ; Partie III
(Q38–Q59, cellule Li-ion : redox, cristallographie de LiNiO₂, charge à courant constant, trapèzes).

## 3. Vérifications refaites (indépendantes)

- **Q4/Q9/Q10** : linéarisation de $\partial_t(\mu A) + \partial_x(\mu A v) = 0$ → (1) ; avec $a_1 = A_0 D p_1$
  et $\mu_1 = \mu_0\chi_s p_1$ → (5) $(\chi_s+D)\partial_t p_1 + \partial_x v = 0$ ; avec (2)
  $\mu_0\partial_t v = -\partial_x p_1$ → d'Alembert, $c^2 = 1/(\mu_0(\chi_s+D))$. Unité vérifiée
  ($\mathrm{s^2\cdot m^{-2}}$ au dénominateur). ✓
- **Q11** : $c = 1/\sqrt{1{,}3 \times 11{,}7\times10^{-6}} = 1/\sqrt{1{,}521\times10^{-5}} = 1/(3{,}90\times10^{-3})
  \approx 256$ m/s ✓ (cohérent avec une célérité réduite par la souplesse du tube).
- **Q19/Q21** : $V = V_{max}(1-e^{-(X-X_{min})/20})$ inversée : $X = X_{min} - 20\ln(1-V/V_{max})$ ;
  à $V = 20$, $e^{-(d-7)/20} = 1/3$, $d = 7 + 20\ln 3 = 28{,}97 \approx 29$ m ✓. Règle des 2 s à 20 m/s :
  40 m > 29 m ✓.
- **Q28/Q30** : Euler explicite $x_n^{m+1} = x_n^m + (t_{m+1}-t_m)f(x_{n-1}^m - x_n^m)$ ; cohérence des
  indices de la matrice $L$ ($L[n,0] = -nd$, $L[0,:] = resultat[0]$, boucles `range(1,M)` ×
  `range(1,N)`) ✓.
- **Q33–Q35** : $\dot y_n = f'(d)(X_n-d)$ (8) ; $\dot X_n = f'(d)(X_{n-1}-X_n)$ ; milieu continu
  $X(x+d,t) \approx X + d\partial_x X$ → $\partial_t X = c\partial_x X$ avec $c = d f'(d)$ ✓. À $d = 29$ m :
  $f'(d) = (30/20)e^{-(d-7)/20} = 1{,}5 \times (1/3) = 0{,}5$ s⁻¹, $c \approx 14{,}5$ m/s ✓.
- **Q36/Q37** : (9) non invariante par $t\to-t$ ni par $x\to-x$ ; $X(x,t) = X_0(x+ct)$ solution, propagation
  vers les $x$ décroissants ✓.
- **Q42–Q44** : $x_{\mathrm{Ni}}(\mathrm{LiNiO_2}) = +\mathrm{III}$, $x_{\mathrm{Ni}}(\mathrm{NiO_2}) = +\mathrm{IV}$ ;
  bilan $\mathrm{LiC_6 + NiO_2 \rightleftharpoons C_6 + LiNiO_2}$ ; $q = F/M = 96\,500/98 = 984{,}7$ C/g
  $= 0{,}2735$ A·h/g ✓.
- **Q45** : $196 \times 3{,}7 = 725{,}2$ V ✓ (les 46 cellules en parallèle ne changent pas la tension).
- **Q47–Q50** : cfc → 4 O²⁻ ; Z = 4 → 4 Ni (100 % des 4 sites octaédriques), 4 Li⁺ (50 % des 8 sites
  tétraédriques) ; $a = 2(140+64) = 408$ pm ; $r_{max,t\acute{e}tra} = a\sqrt3/4 - 140 = 36{,}7$ pm
  $< r(\mathrm{Li^+}) = 60$ pm → maille déformée ✓.
- **Q51–Q54** : millman en A et B, ALI linéaires ($V_A = V_B$, $V_D = U$) → $V_C = V_2 + U - V_1$
  et $V_C = U + R_1 I$ → $I = (V_1-V_2)/R_1$, constante si $V_1, V_2$ constantes ✓.
- **Q56–Q59** : $Q_{k+1} = Q_k + (t_{k+1}-t_k)(I_k+I_{k+1})/2$ (trapèzes) ; $Q_{max} = 3{,}9$ A·h
  $= 14\,040$ C ; $m = Q_{max}M/F = 14\,040 \times 98/96\,500 = 14{,}3$ g ✓.
- **Code (Q14–Q17, Q23–Q30, Q58)** : indexation à partir de 0 (`mesures[4][13]` pour le 5ᵉ jour entre
  13 h et 14 h) ; `np.sum(mesures[i])` ; boucles emboîtées pour le maximum avec mémorisation de
  `jour, heure = i+1, j` ; `plt.bar(heure, mesures[0])`, `grid`, `xlabel`, `ylabel`, `title` ;
  `M = len(resultat[0])`, `L = np.zeros((N,M))`, `T = resultat[1]` ; récurrence d'Euler cohérente avec
  Q28. ✓

## 4. Limites de la source et traitement retenu (rien d'inventé)

| Élément | Limite | Traitement dans les corrigés |
|---|---|---|
| `sujet.txt` TPC 2024 | page de garde seule (PDF scanné) | texte PC7MO 2024 utilisé (épreuve identique, même convention que le lot 2025, vérifié sur 2019) ; hypothèse signalée ici et dans la présentation |
| Mention calculatrice | absente de la garde TPC | mention de la garde PC7MO de la même épreuve (« calculatrices autorisées ») |
| Figures 1–3, 5, 6, 8–10, 13 | images non OCRisées | aucune valeur lue dessus ; descriptions textuelles données |
| Figure 4 (Q17) | diagramme à bâtons en image | instructions 4 complétées conformément à l'annexe matplotlib et à la légende de l'énoncé |
| Figure 7 (Q31) | propagation du ralentissement en image | sens de propagation et ordre de grandeur donnés par le modèle ($c = d f'(d) \approx 14$ m/s) ; aucune valeur lue sur la figure |
| Figure 11 | courbes I(t), U(t) de la charge en image | phases décrites depuis le texte (I = 2,8 A puis U = 3,7 V) |
| Figure 12 (Q51–Q54) | montage à deux ALI en image | nœuds A, B, C, D reconstruits depuis les questions Q51–Q54 (millman en A et B, suiveur ALI2) |
| Équation (1) de Q4 | dénominateurs partiellement lisibles dans l'extraction | reconstruite par la linéarisation complète de Q3 (cohérente avec (5), (2), (3), (4)) |
| Algorithme 2 (Q30) | coquille d'extraction `range[instruction 7.3]` (crochets) | interprétée comme `range(1, N)`, cohérent avec le reste du squelette |
| Constantes | $D = 5{,}1\cdot10^{-6}$ Pa⁻¹, $\chi_s = 6{,}6\cdot10^{-6}$ Pa⁻¹, $\mu_0 = 1{,}3$ kg·m⁻³, $X_{min} = 7$ m, $V_{max} = 30$ m/s, $F = 96\,500$ C·mol⁻¹, $M = 98$ g·mol⁻¹, rayons 140/64/60 pm | recopiées telles quelles du texte extrait |

## 5. Erreurs et corrections

Aucune copie source à relire dans ce lot. Lors de la rédaction : une première version de Q36 contenait
une coquille de caractères parasites dans la phrase sur la réversibilité temporelle — corrigée
immédiatement. Aucun bloc `[!JURY]` n'est présent (la filière TPC ne publie pas de rapport de jury pour
cette épreuve ; aucune citation de rapport n'a été inventée).

## 6. Incertitudes restantes

- **Identité TPC7MO 2024 = PC7MO 2024** : forte présomption (épreuve « Modélisation de systèmes physiques
  ou chimiques » commune aux filières PC et TPC, constatée page pour page en 2019 ; même convention
  retenue et signalée dans le lot 2025), mais non vérifiable page à page ici faute d'OCR du PDF TPC.
- **Q31** : la vitesse de propagation du ralentissement est donnée par le modèle ($c = d f'(d)
  $\approx 14$ m/s) ; la lecture directe sur la figure 7 (image) n'a pas été faite.
- **Q12** : la justification des 15 jours est qualitative (fatigue du tube, $\approx 5\times10^4$
  écrasements cumulés) à partir des ordres de grandeur du tableau `mesures` ; aucune valeur lue sur une
  figure.
- **Figures 4, 7, 11, 12** : images non OCRisées ; les questions associées sont traitées par la méthode
  et les relations du texte, sans valeur inventée.

## 7. Fichiers produits

Dans `data/generated/corriges/_lot/ccinp_tpc_modelisation-de-systemes-physiques-ou-chimiques_2024/` :
`corrige-brut_..._2024.md` (24,8 ko), `corrige-guide_..._2024.md` (32,4 ko, soit ≈ 1,31× le brut,
conforme au gabarit ≥ 1,2×), et la présente `revue_..._2024.md`. **Pas de `meta.json`** (consigne
explicite de ce lot).
