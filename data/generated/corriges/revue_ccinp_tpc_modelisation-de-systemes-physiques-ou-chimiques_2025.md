# Revue — ccinp_tpc_modelisation-de-systemes-physiques-ou-chimiques_2025

Relecture du corrigé rédigé par IA (brut + guidé) pour l'épreuve CCINP TPC « Modélisation de systèmes
physiques ou chimiques », session 2025. Pas de copie IA source dans ce lot : la revue documente ici la
lecture de la source, les vérifications refaites et les limites, conformément à `docs/CORRIGES.md`.

## 1. Sources et périmètre

- `data/sources/annales/ccinp_tpc_modelisation-de-systemes-physiques-ou-chimiques_2025/sujet.txt` : lu en
  entier — il ne contient que la **page de garde** (code TPC7MO, durée 4 h) ; le `sujet.pdf` associé est un
  scan sans couche de texte (non OCRisé dans le dépôt).
- Texte intégral retenu : `data/sources/annales/ccinp_pc_modelisation-de-systemes-physiques-ou-chimiques_2025/sujet.txt`
  (PC7MO 2025, lu en entier, 16 pages, 3 parties + 2 annexes, Q1–Q45), épreuve **identique** à celle de la
  filière TPC : constaté sur la session 2019, où PCMS006 et TPCMO06 ont le même contenu page pour page.
  Hypothèse de travail retenue et signalée ici : TPC7MO 2025 = PC7MO 2025 (sujet « Impact de la carbonatation
  d'un béton sur son intégrité structurelle »).
- Épreuve : 4 h, calculatrices interdites (mention de la page de garde PC7MO de la même épreuve), numpy et
  matplotlib supposés chargés ; annexe 1 (rappels Python) et annexe 2 (algorithme de Newton).

## 2. Questions traitées

Les 45 questions (Q1–Q45, avec sous-parties a/b/c) sont traitées dans l'ordre dans le brut et dans le
guidé, en `### Q<n>` + `#### Solution`. Répartition : Partie I (Q1–Q18, acidification, pH, Newton) ;
Partie II (Q19–Q36, Fick, diffusion-réaction, Euler, seuillage, tracé) ; Partie III (Q37–Q45, corrosion,
Pourbaix, Faraday, traitement d'image).

## 3. Vérifications refaites (indépendantes)

- **Q6/Q11** : cohérence $K_1 = K_{a1}/K_E$ (log K1 = 14 − 6,4 = 7,6) et $K_2 = K_{a2}/K_E$ (3,7) ✓.
  Chaînage Ca(OH)₂ + H₂CO₃ ⇌ CaCO₃ + 2H₂O de constante $K_pK_1K_2/K_c$ →
  $[\mathrm{H_2CO_3}] = K_c/(K_1K_2K_p)$, $\log = -8{,}4-7{,}6-3{,}7+5 = -14{,}7$ → $2{,}0\times10^{-15}$ mol/L ✓.
- **Q12** : $p_{CO_2}^* = 10^{-14{,}7}/(4\times10^{-2}) \approx 5{,}0\times10^{-14}$ bar ;
  $x_{CO_2}^* \approx 5{,}0\times10^{-14} = 5{,}0\times10^{-12}\ \% \ll 0{,}04\ \%$ → risque de carbonatation
  à l'air ambiant (où $[\mathrm{H_2CO_3}] = 1{,}6\times10^{-5}$ mol/L) ✓.
- **Q13/Q17/Q18** : racine de $f(x) = 2K_p/x^2 - x$ (termes dominants) : $x^3 = 2K_p = 2\times10^{-5}$,
  $x \approx 2{,}7\times10^{-2} = 10^{-1{,}57}$ mol/L, cohérent avec la valeur annoncée $OH_{Sol} = 10^{-1{,}6}$ ;
  pH = 14 − 1,6 = 12,4 ; pH > pKa2 → CO₃²⁻ prédominant ✓.
- **Q22** : vérification analytique que (6) satisfait $y' = k_1c_0e^{-k_1t} - k_2y$ et $y(0)=0$ ✓.
- **Q32** : réécriture de (7) discrétisée : $A = M/dt$, $B = M/dt + 2D/dx^2 - k_2\alpha$, $C = D = D/dx^2$
  avec $M = \varphi(1-S+\alpha S)$ ✓ (le terme de réaction −k₂α est bien dans B).
- **Q40** : avec $M_1 = 55{,}85$, $M_2 = 89{,}85$ g/mol, $\rho_1 = 7{,}87$, $\rho_2 = 3{,}4$ g/cm³ (valeurs
  usuelles de cours, signalées comme telles) : $\delta V/V_1 = 3{,}72 - 1 \approx 2{,}7$ ✓.

## 4. Limites de la source et traitement retenu (rien d'inventé)

| Élément | Limite | Traitement dans les corrigés |
|---|---|---|
| `sujet.txt` TPC 2025 | page de garde seule (PDF scanné) | texte PC7MO 2025 utilisé (épreuve identique, vérifié sur 2019) ; hypothèse signalée ici et dans la présentation |
| Figures 1–10 | images non OCRisées | aucune valeur lue dessus ; méthodes données |
| Q35 (figure 5) | courbe du front = image | méthode : intersection de la courbe avec 15 cm ; aucune valeur numérique inventée |
| Q38 (figure 7, Pourbaix) | diagramme = image | placement standard des domaines du fer (cours), frontière Fe/Fe²⁺ à ≈ −0,44 V/ESH ; signalé |
| Équation (2) de Q13 | fractions mal alignées dans l'extraction | reconstruite à partir de (1) par les substitutions KE, Kp, Kc, K2 ; cohérente avec OH_Sol = 10⁻¹·⁶ annoncé |
| Formule de Q41c | forme partiellement lisible | dérivation r(t)² = r_s² + IMt/(πLFzρ₂) ; forme de l'énoncé r(t) = K_r√t + r_0 avec K_r = √(IM/(πLFzρ₂)), r_0 = r_s |
| Script figure 4 / figure 10 | squelettes partiellement OCRisés | instructions complétées conformément aux squelettes et aux noms de variables imposés |

## 5. Erreurs et corrections

Aucune copie source à relire dans ce lot. Lors de la rédaction : une première version de Q11 donnait
$[\mathrm{H_2CO_3}] = K_p/(K_1K_2K_c)$ (signe inversé) — corrigée en $K_c/(K_1K_2K_p)$ après recombinaison
des quatre équilibres (vérifiée numériquement, §3). Aucun [!JURY] n'est cité (la filière TPC ne publie pas
de rapport de jury pour cette épreuve ; aucune citation de rapport n'a été inventée).

## 6. Incertitudes restantes

- Identité TPC7MO 2025 = PC7MO 2025 : forte présomption (2019 identique, épreuve « mutualisée » dans la
  banque), mais non vérifiable page à page ici faute d'OCR du PDF TPC.
- Q35 : la valeur de l'instant (lecture sur la figure 5) n'est pas déductible du texte ; seule la méthode
  est donnée.
- Q41c : la forme exacte de la formule imprimée (r(t) = K_r√t + r_0) est partiellement lisible ; la relation
  exacte dérivée est r(t)² = r_s² + K_r²t.

## 7. Fichiers produits

Dans `data/generated/corriges/_lot/ccinp_tpc_modelisation-de-systemes-physiques-ou-chimiques_2025/` :
`corrige-brut_...md` (21,8 ko), `corrige-guide_...md` (31,6 ko, soit ≈ 1,45× le brut, conforme au gabarit
≥ 1,2×), et la présente `revue_...md`. **Pas de `meta.json`** (consigne explicite de ce lot).
