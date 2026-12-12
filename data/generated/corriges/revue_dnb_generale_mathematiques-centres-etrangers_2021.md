# Revue — DNB Générale — Mathématiques — Centres étrangers 2021

## Périmètre

Relecture des deux corrigés (`corrige-brut_…` et `corrige-guide_…`) produits pour le sujet
`data/sources/annales/dnb_generale_mathematiques-centres-etrangers_2021/sujet.txt` (DNB série
générale, mathématiques, centres étrangers, session 2021, sujet 21GENMATG11). Pas de copie
source distincte : le corrigé a été rédigé directement à partir du sujet, relu ensuite contre
lui. Aucun rapport de jury DNB n'a été mobilisé : aucun bloc `[!JURY]` dans les deux corrigés
(aucune citation de rapport n'est possible sans document source).

## Contrôles effectués

- **Recalcul complet de toutes les applications numériques** :
  - Ex1 Q1 : $360 = 2^3 \times 3^2 \times 5$ (produit de contrôle $8 \times 9 \times 5 = 360$) ;
  - Ex1 Q3 : $\frac{15}{6} \times \frac{7}{25} = \frac{7}{10}$, somme $\frac{35}{10} + \frac{7}{10} = \frac{42}{10} = \frac{21}{5}$ (irréductible, contrôle $21/5 = 4{,}2$) ;
  - Ex1 Q4 : $1737^3 = 5\,240\,822\,553$, volume $\frac{4}{3}\pi R^3 \approx 2{,}195 \times 10^{10}$ km³ → réponse D ; réponses A (≈ $10^{18}$ km³, million de fois trop grande et hors écriture scientifique), B et C éliminées par ordre de grandeur ;
  - Ex1 Q5 : réciproque de Pythagore $10^2 + 24^2 = 676 = 26^2$ ; angles $\arctan(10/24) \approx 22{,}6° \to 23°$ et $\arctan(2{,}4) \approx 67{,}4° \to 67°$, somme $90° + 23° + 67° = 180°$ ; périmètre 60 mm, aire 120 mm² ;
  - Ex2 : tableau à double entrée recouvert case par case ; P(score 10) = 3/36 ; P(multiple de 4) = (3+5+1)/36 = 1/4 ; premiers $1+2+4+6+2 = 15$ issues et scores > 7 : $5+4+3+2+1 = 15$ issues, soit 5/12 dans les deux cas (démonstration demandée, cohérente) ;
  - Ex3 : B(2) = $(2+3)(2-5) = -15$ ; C(x) = $7x+3-x = 6x+3$ ; $S = \{-3\,;\,5\}$ ; $6x+3 = 3x \Rightarrow x = -1$, vérifié par réinjection ($C(-1) = -3 = A(-1)$) ;
  - Ex4 : EC = 142 m ; Thalès $AE = 51{,}25 \times 142/11{,}25 \approx 646{,}89$ m, DE ≈ 595,64 m ≈ 596 m (valeur annoncée par l'énoncé, confirmée) ; Pythagore $AB = \sqrt{51{,}25^2 - 11{,}25^2} = \sqrt{2500} = 50$ m ; pente $= DB/AB = 11{,}25/50 = 0{,}225 = 22{,}5\%$ (valeur annoncée, confirmée) ;
  - Ex5 : tableaux recalculés (A : 73/219/365 ; B : 127/201/275 ; C constant) ; $18x = 90 \Rightarrow x = 5$ (montant commun 182,50 €) ; budget 320 € → 8 journées (A), 12 (B : $90 + 12 \times 18{,}5 = 312$ €, 13 journées = 330,50 € > 320), 0 (C) ; seuil $x \geq 358{,}5/18{,}5 \approx 19{,}4 \Rightarrow 20$ journées.
- **Cohérence des déductions sur l'exercice 3** (voir limites ci-dessous) : l'expression du programme A est confirmée par trois questions indépendantes du sujet (1a « on obtient 3 » pour le départ 1, question 3 « toujours le triple », question 5 où C et A sont comparés) ; celle du programme B par l'enchaînement 1b (départ 2 → −15) et 4a→4b (résoudre $(x+3)(x-5)=0$ puis « pour quelles valeurs B affiche 0 »). Les deux expressions sont mutuellement cohérentes et toutes les questions de l'exercice sont alors résolubles au niveau troisième.
- **Complétude** : les 5 exercices et toutes leurs sous-questions (1a–1b–2–3–4a–4b–5 pour l'exercice 3, 1–2a–2b–3a–3b–3c pour les parties de l'exercice 2, etc.) sont traités dans la numérotation du sujet, dans les deux corrigés ; les trois tableaux d'annexe (Ex1 Q5, Ex2 tableau double entrée, Ex5 Q1) sont complétés.
- **Forme** : en-têtes et avertissement conformes, signature `**Rédaction** · DeepSeek V4.1 Flash via Fireworks Nexus high · vitesse standard` présente dans les deux fichiers ; sections `## Présentation du sujet` et `## Bilan` présentes dans les deux ; gabarit à questions (`### Q…` puis `#### Solution`) ; encadrés `[!INDICATION]`/`[!METHODE]`/`[!PIEGE]` uniquement dans le guidé, aucun dans le brut ; indications ne livrant pas les résultats ; LaTeX : pas de `\begin{align}`, `\newcommand` ni TikZ, calculs multi-étapes en `aligned` (une étape par ligne), pas de relations multiples séparées par `\quad` ou des virgules dans un même bloc ; encodage UTF-8 sans caractères de contrôle ni emoji ; aucune marque ni nom de site dans le contenu.

## Défauts et limites

| # | Question | Nature | Gravité | Traitement |
|---|---|---|---|---|
| 1 | Ex1 Q2 a)–c) | Figure du pavage (triangles BEJ, AMH, AIH, AMD) illisible dans la source texte : les noms exacts des triangles images ne peuvent pas être restitués | Limite de source — mineure | Méthode complète donnée dans les deux corrigés (invariance de B sur l'axe (BD), vecteur de translation $\overrightarrow{EB}$, sommet commun A) ; la réponse n'est formulée que pour ce qui est déductible du texte ; limite signalée en présentation et ici |
| 2 | Ex1 Q2 c) | La nature exacte de la transformation (rotation de centre A d'un quart de tour vs symétrie d'axe passant par A) et son sens ne peuvent pas être confirmés sans la figure | Limite de source — mineure | Formulation volontairement restreinte aux deux transformations compatibles avec l'information « sommet A commun » ; pas d'invention d'angle ni de sens |
| 3 | Ex3 (toutes) | Les captures Scratch des programmes A et B sont des images non lisibles dans la source texte | Limite de source — mineure | Expressions déduites de l'enchaînement des questions du sujet (A : $3x$, confirmé par 1a + Q3 + Q5 ; B : $(x+3)(x-5)$, confirmé par 1b + 4a→4b) ; déduction explicitée en présentation du guidé et contrôlée par réinjection sur toutes les questions |
| 4 | Ex5 Q3 a) | Le graphique page 7 est une page sans texte : l'association (d1)/(d2)/(d3) ↔ f/g/h ne peut pas être lue | Limite de source — mineure | Critères d'identification donnés (droite par l'origine = h, horizontale à 448,5 = g, ordonnée à l'origine 90 moins pentue = f) ; les questions 3b et 3c, qui n'exigent pas l'affectation des droites, sont traitées complètement |
| 5 | Ex4 Q3 | Arrondi : 4,47 min s'arrondit à la minute la plus proche en 4 min, arrivée 9 h 59 | Information | Contrôle effectué ; la démarche ($t = 0{,}596/8 = 0{,}0745$ h ≈ 4,5 min) est explicitée dans les deux corrigés pour que l'arrondi soit vérifiable |

Aucune erreur de calcul, aucun contresens sur l'énoncé et aucune question non traitée n'ont été relevés à la relecture. Aucun défaut bloquant, aucune erreur majeure ; les limites ci-dessus sont toutes des limites de l'extraction texte du sujet (figures et captures en images), assumées et signalées dans les corrigés eux-mêmes.
