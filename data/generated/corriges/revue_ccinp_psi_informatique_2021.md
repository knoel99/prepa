# Revue — CCINP PSI Informatique 2021

Relecture du corrigé rédigé par IA (brut et guidé) pour l'épreuve CCINP PSI Informatique 2021 (sujet « Autour des montres multisports »).

- **Couverture** : les 24 questions du sujet (Q1 à Q24, trois parties indépendantes) sont traitées, dans la numérotation du sujet, dans le brut comme dans le guidé ; chaque question du guidé comporte au moins une indication (`[!INDICATION]`) avant sa `#### Solution`, et les blocs `[!METHODE]` / `[!PIEGE]` n'apparaissent que dans le guidé. Le guidé (32 274 o) fait 1,86 fois le brut (17 308 o), au-delà du minimum de 1,2 exigé.
- **Vérifications de fond effectuées** :
  - Q1 : lignes 2 à 8 relues — `split('\n')`, indice via `indice_GPGGA`, liste vide par défaut, test de présence, suppression du `'$'` (`[1:]`), `split(',')`, `pop(len-2)` qui retire le champ vide précédant `'*64'` ; cohérent avec `testCS` (`trame[-1][1:]`).
  - Q6 : rejoué à la main — `cs = 71 ^ 80 ^ 71 = 80`, `csHex = hex(80)[2:] = '50'`, comparaison `'50' == 'A0'` fausse → `testSC(['GPG','*A0'])` renvoie **False** ; cohérent avec `hex(0b01010000) = '0x50'` donné en annexe 2.
  - Q7 : `9*3600 + 28*60 + 28.00 = 34108` s, cohérent avec la ligne d'exemple `34108,...` de la partie I.5.
  - Q8 : `47 + 54,68988/60 = 47,911498°` et `1 + 54,69147/60 = 1,9115245°` ; signe appliqué selon la convention textuelle de I.4 (N+, S−, O+, E−) ; voir point d'attention ci-dessous.
  - Q10 : comptage caractère par caractère de la ligne d'exemple = 38 octets ; `3600 × 38 = 136 800 o/h` ; `200 × 136 800 = 27 360 000 o ≈ 27 Mo`.
  - Q11 : stockage binaire proposé à 18 o/point → `200 × 3600 × 18 = 12 960 000 o ≈ 13 Mo < 20 Mo` ; la compression ou la réduction de la fréquence d'échantillonnage sont mentionnées en alternative.
  - Q12 : discrétisation rejouée — trapèzes sur `[t_k, t_k+T_e]`, `G = π f_c T_e = π f_c/f_e`, récurrence retrouvée à l'identique ; dans le programme de la Q19, `G = 0.628` correspond bien à `f_c ≈ 10 Hz` à `f_e = 50 Hz`.
  - Q14 : test du `while` = négation de (P1 > P0 et P1 > P2 et les trois > seuil) ; l'indice renvoyé est bien celui de P1.
  - Q15 : `int(3/0,02) = 150` points = 3 s ; période moyenne `(pics[-1]-pics[0])*Te/(len(pics)-1)` en secondes ; `60/periode_moy` en bpm ; la fenêtre de 3 s garantit au moins un pic pour toute période < 3 s (fréquence > 20 bpm), hypothèse cohérente avec la plage [30, 220] bpm.
  - Q16/Q18 : `f_k = k*f_e/N` ; pour N = 300 et `f_e = 50`, la bande [0,5 ; 3,67] Hz correspond à `k` entre 3 et 22, cohérent avec la figure 3 (0,5 à 4 Hz).
  - Q17 : `S(0) = Σ s_n ≈ 300 N ≈ 9×10^4` pour N = 300, ordre de grandeur 10^5 cohérent avec la figure 2.
  - Q19 : `∆t = 600/50 = 12 s` ; ligne 69 = fréquence dominante × 60 → bpm ; lignes 70-71 = glissement d'une seconde = `fe` = 50 points.
  - Q20 : `h(0) = 0`, `h(T/2) = 1`, `h(T) = 0` → cosinus relevé nul aux deux bords, réponse déduite de la formule.
  - Q22–Q24 : requêtes SQL relues (filtre `Idm = 1`, calcul `3.6*Distance/Temps`, sous-requête `UNION` des deux directions de la relation d'amitié + jointure + `WHERE Type='marche'`).
- **Points d'attention signalés** :
  - **Q8 / partie I.5** : l'énoncé fixe « Ouest positif, Est négatif », mais la ligne d'exemple du fichier texte (`001.911526`) est positive alors que les trames de l'exemple sont en E — incohérence interne de l'énoncé. Le corrigé suit la convention textuelle de I.4 (E → négatif) pour `convAngle`, conformément à la consigne de l'énoncé sur les erreurs suspectées ; la divergence avec la ligne d'exemple est signalée ici.
  - **Q20** : les quatre propositions du document réponse sont des images non lisibles dans le texte source ; la réponse (courbe nulle en `Td` et `Tf`, égale à 1 au milieu) est déduite de la formule de la fenêtre de Hann donnée dans l'énoncé. Aucune proposition n'est « inventée ».
  - **Figures 1 à 4 illisibles** : Q17 (pic à f = 0 = composante continue du signal) et Q19 (`∆t = 12 s`, glissement de 1 s) sont déduits du texte et des formules ; aucune valeur numérique non fournie par l'énoncé n'est inventée.
  - **Q19, ligne 68** : le programme appelle `TFD(partSignal, fe)` alors que la fonction `TFD` de Q16 prend la période `Te` en second argument ; le corrigé explique la ligne 69 telle quelle et complète les lignes 70-71 (glissement de `fe` points = 1 s) sans réécrire le programme ; l'ambiguïté `fe`/`Te` de l'énoncé est signalée ici.
  - **Q15** : si une fenêtre de 3 s ne contenait aucun pic, `detectionPics` renverrait `len-2` et un pic fictif serait ajouté ; signalé comme hypothèse de validité (fréquence > 20 bpm), cohérente avec la plage [30, 220] bpm de la suite.
- **Forme** : en-tête conforme (`# CCINP PSI — Informatique 2021 · Corrigé` / `· Corrigé guidé`, avertissement en italique, signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée`) ; sections `## Présentation du sujet` et `## Bilan` présentes dans le brut et le guidé ; questions en `### Q<n>` suivies de `#### Solution` ; titres de parties en `##` ; indications `> [!INDICATION]` avant chaque solution dans le guidé uniquement, avec rappels de cours par partie ; formules en blocs `$$…$$` appariés, une relation par bloc ; pas de `\begin{align}`, de `\newcommand`, de TikZ, ni de matrices (aucun `pmatrix` nécessaire) ; code en blocs ` ```python ` / ` ```sql ` ; aucun caractère de contrôle ; pas de `meta.json` produit (hors consigne de ce lot).
- **Compteurs** : erreurs majeures : 0 ; erreurs mineures : 0 ; questions non traitées : 0.
