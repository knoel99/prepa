# Revue — CCINP MP Physique 2016 (corrigés brut et guidé)

Relecture des deux corrigés rédigés pour `ccinp_mp_physique_2016` (source : `data/sources/annales/ccinp_mp_physique_2016/sujet.txt`, lu en entier).

## Couverture

- **52 questions traitées** dans le brut et dans le guidé (52 `#### Solution` chacun) : I.1, I.2, I.3, I.4, I.5.a, I.5.b, I.6, I.7, I.8.a–d, I.9, I.10.a–c ; II.1, II.2, II.3, II.4.a, II.4.b, II.5, II.6, II.7.a–d, II.8.a, II.8.b, II.9.a–f, II.10.a–e, II.11, II.12 ; III.1–III.10. Aucune question sautée.
- Les titres de questions suivent la **numérotation exacte du sujet** (I.1 … III.10, sous-questions en `### I.5.a` etc.), le sujet n'ayant pas de numérotation « Qn ».
- Sections `## Présentation du sujet` et `## Bilan` présentes dans les deux fichiers ; en-têtes conformes (`· Corrigé` / `· Corrigé guidé`, avertissement, signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée`).
- Guide : 67 blocs `> [!INDICATION]` (1 à 3 par question, gradués, aucun ne donne le résultat), blocs `[!METHODE]`/`[!PIEGE]`, compléments de cours par partie ; taille 39 211 octets ≈ **1,58 × le brut** (24 776 octets), conforme au requis ≥ 1,2×.
- LaTeX : aucun `\begin{align}`, `\newcommand`, tikz, aucune matrice (pmatrix non nécessaire) ; `$$` par paires, **une relation par bloc** ; résultats finaux en `\boxed{…}`. Aucun caractère de contrôle (vérifié : 0 occurrence de `\x00–\x08, \x0b, \x0c, \x0e–\x1f, \x7f` dans les deux fichiers).

## Limites de la source et hypothèses (principales)

Le `sujet.txt` est une extraction texte **sans les formules en ligne** (les maths du PDF n'ont pas été extraites) **ni l'OCR des figures 1 à 3**. Conséquences, traitées selon la règle « méthode + réponse déductible, limite signalée, rien d'inventé » :

1. **Formules manquantes restituées par le contexte physique** : relations d'Einstein–de Broglie (I.1, I.4), $p = h/\lambda$ dans un milieu d'indice (I.3), $q$ du phonon (I.8.a), $q = (4\pi n/\lambda_{inc})\sin(\theta/2)$ donné dans l'énoncé (I.10), $\Delta L = 2d$ (II.1), formule de la somme géométrique et facteur d'Airy (II.9.b–c), $k = \sqrt{2mE}/\hbar$ (III), $\langle x^2\rangle$ de III.9. Toutes ces formules sont les formes standard, cohérentes avec les données chiffrées de l'énoncé.
2. **`λinc` non lisible dans le texte** : pris égal à **532 nm**, valeur déduite de la cohérence interne de l'énoncé — le tableau 1 donne un décalage Brillouin de 5,4 GHz à θ = 90° pour l'eau à 50 °C (V = 1 525 m/s, n = 1,33), et la formule de I.10.a donne alors `λinc = 2nV sin45° / 5,4 GHz ≈ 531 nm`. Toutes les applications numériques en dépendant (I.10.b, II.8.b, II.10.b, II.11) sont données avec cette hypothèse, rappelée dans la présentation des deux corrigés.
3. **Figures 1, 2, 3 (images non OCRisées)** : décrites en texte (schéma des vecteurs quantité de mouvement pour le choc photon-phonon ; interféromètre en incidence normale et oblique). Les questions qui s'y appuient (I.9, I.10, II.1, II.9) donnent la méthode et la réponse déductible du texte ; aucune valeur de figure n'est inventée. Les allures de courbes demandées (II.4.a, II.7.d, III.5) sont tracées en blocs `text`.
4. **Tableau 1 (II.8.a)** : lu tel quel dans le texte (G = 0,89/0,99 ; décalages 0,0 / 5,4 / 9,6 / 15,0 / 21,4 / 25,6 / 30,0 GHz) ; l'affectation des ordres p, p+1, p+2 et des fréquences νinc, ν+, ν− en est déduite (repliement 15 − 5,4 = 9,6 GHz).

## Vérifications de cohérence effectuées

- I.10.b (5,4 GHz à 90°) = valeur du tableau 1 : cohérence croisée OK.
- II.8.b : V(eau métastable) = 1,36×10³ m/s < V(eau saturante) = 1,525 km/s, cohérent avec un état métastable (vitesse du son abaissée).
- II.10.b : p = 2 × 1,2615 cm / 532 nm ≈ 47 426, entier à l'arrondi près (d0 donné à 5 chiffres) : OK.
- II.11 : Δλmin ≈ 0,09 pm très inférieur à ΔλBrillouin ≈ 5,1 pm, et largeur des pics en fréquence (~0,2 GHz) très inférieure à 5,4 GHz : la conclusion « doublet résolu » est cohérente.
- III.9 : ⟨x²⟩ = a²(1/3 − 2/π²) recalculé par intégration (intégration par parties) ; Δx ≈ 0,36a < a, cohérent avec le confinement. III.6/III.10 : E₁ = π²ℏ²/(8ma²) du même ordre que ℏ²/(ma²) ~ (Δp)²/2m : cohérent.

## Erreurs trouvées et corrigées pendant la relecture

- **Caractères parasites** (caractères de contrôle 0x1f/0x0c issus d'échappements, et caractères CJK égarés) insérés dans une première version du brut (II.5), du guide (II.5, II.11, III.3, Bilan) et de la revue : fichiers réécrits intégralement ; vérification finale : 0 caractère de contrôle dans les deux corrigés.
- Aucune erreur de physique relevée sur les 52 solutions ; les points sensibles (signe du décalage Brillouin selon annihilation/création, facteur n dans le milieu, critère de non-recouvrement Z > 2Δν+, largeur à mi-hauteur en phase Δδ = ρ) sont explicités et signalés en `[!PIEGE]` dans le guidé.

## Questions non traitées / non vérifiables

Aucune question non traitée. Non vérifiables sur la seule source texte : la valeur exacte de λinc (hypothèse 532 nm, voir ci-dessus) et le contenu graphique des figures 1–3 (décrits, non lus).

## Bilan de la revue

- Erreurs majeures : 0. Erreurs mineures corrigées : artefacts d'encodage (caractères de contrôle et caractères CJK) dans les premières versions, retirés par réécriture. Questions non traitées : 0.
- Hypothèses documentées : λinc = 532 nm (déduit du tableau 1) ; formules en ligne restituées par le contexte.
