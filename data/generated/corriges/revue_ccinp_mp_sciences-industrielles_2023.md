# Revue — CCINP MP Sciences industrielles 2023 (corrigé IA)

Relecture du corrigé brut et du corrigé guidé rédigés par IA (mistral-large-4 high), à partir de la source `data/sources/annales/ccinp_mp_sciences-industrielles_2023/sujet.txt` (extraction texte du sujet MP7SI 2023, 20 pages + 4 pages de DR).

## Couverture

- **41 questions traitées sur 41** (Q1–Q41), dans la numérotation du sujet, dans les deux fichiers. Aucune question sautée.
- Trois parties couvertes : I (stabilité, Q1–Q12), II (asservissement, Q13–Q30), III (informatique, Q31–Q41).
- Sections `## Présentation du sujet` et `## Bilan` présentes dans le brut et le guide ; en-têtes conformes ; `> [!INDICATION]` avant chaque `#### Solution` du guide.

## Erreurs trouvées et corrections apportées (relecture)

| Question | Nature | Gravité | Correction |
|---|---|---|---|
| Q2 | Risque de faire apparaître 2Fw dans le bilan de la machine entière (le câble est interne à Σ) | moyenne | Isolement explicite de Σ = {S1,S2,S3} ; 2Fw n'apparaît que pour l'isolement de S3 (Q1) ; piège signalé dans le guide |
| Q2–Q3 | Signe de la condition de basculement (Fg = 0, chenille gauche qui se décolle) | moyenne | Condition écrite (Mg − Fsol)a + (R Fsol − Mgr) cos θ = 0, vérifiée cohérente avec b% = 100\|r cos θ\|/a donné par l'énoncé |
| Q4 | Arrondi de ncp | faible | ncp > 2,72 → ncp,min = 3, avec vérification numérique (ncp = 3 : r ≈ 0,949 m, b% ≈ 45,2 % < 50 % ; ncp = 2 : b% ≈ 63,5 %) |
| Q5 | Signe de Feq (négatif) et de e | faible | Feq = (m−M)g − 2Fw < 0 ; e = (Mgr − RFsol)/(Mg − Fsol), cohérent avec le système (1) de l'énoncé |
| Q9 | Maximum entre les deux chenilles | faible | max(B + A/2, D + C/2) ; dans la posture étudiée (e cos θ > 0) on retrouve exactement la formule de l'énoncé pmax = −Feq/(2Ll)(1 + e cos θ/a + 6 e sin θ/L) |
| Q13–Q14 | Cohérence cinématique (brin amarré au repos en I, brin moteur en J) | moyenne | V = R3ω3 (Q13) combiné à V = −R3ω3 + R1ω1 → 2V = R1ω1 → Req = R1/2, cohérent avec un moufle à deux brins |
| Q16–Q18 | Élimination de la pesanteur par le changement de variable | moyenne | Vérifié : les équations d'équilibre de Q16 éliminent les constantes et redonnent exactement le système (2) de l'énoncé |
| Q19 | Placement des trois blocs H6/H7/H8 de l'annexe 5 (image) | moyenne | Expressions déduites du système (2) (dét. D(p)) ; le placement exact sur le schéma est signalé comme inféré (image non OCR) |
| Q23 | Expression de Kihm | faible | Retour unitaire en vitesse : Kihm·Kgen·Ωm = V = kr·Req·Ωm → Kihm = kr·Req/Kgen ; point de piquage du capteur (Ωm via génératrice) explicité |
| Q26–Q27 | Type de la BO et erreur statique | faible | P : type 0, ε∞ = Vc/(1+K0Kp) ≠ 0 ; PI : type 1, ε∞ = 0 — conforme à l'exigence 2.1.1 |
| Q34 | Unités (cm → mm/s) et vitesse[0] = 0 | faible | Facteur 10 ajouté ; première valeur imposée à 0 ; liste de même longueur que temps |
| Q36–Q37 | Complexités et rôle du test `rang < gauche + k` | faible | Quicksort : O(n²) pire, O(n log n) meilleur ; si rang ≥ gauche + k, les k plus petits sont à gauche, tri droit inutile |

## Limites de la source (images non OCRisées) — signalées, rien d'inventé

- **DR1 (diagramme d'états, Q10)** et **DR2 (chronologie, Q11)** : images sans texte. Méthode donnée (transitions avec gardes déduites de la description séquentielle de l'énoncé ; pmax retenue = enveloppe des formules trapézoïdale/triangulaire ; seuil gravier compact p_sol = 400 kPa du tableau 1, lisible dans le texte). L'instant exact d'alarme (Q11) est une lecture graphique à faire sur le DR2 original — aucune valeur numérique inventée.
- **DR3 (Q28–Q29)** : grille de Bode à compléter, image. Construction du Bode du PI (Kp = 1, Ti = 10 s) entièrement décrite (cassure 0,1 rad/s, +3 dB, phase 90°→0°) ; la valeur de Kp de Q29 est donnée par la méthode (Kp = Kp0·10^(−G_dB(ω150)/20), ω150 lu où la phase vaut −150°) sans valeur chiffrée inventée.
- **D4 (Q30)** : courbes FTBO avec/sans amortisseur, image. Réponse qualitative fondée : l'amortisseur ajoute un mode propre → influe sur la marge de phase/dépassement, pas sur l'erreur statique (type 1 conservé).
- **Annexe 5 (schéma-bloc, Q19/Q23/Q24)** : image. Les fonctions de transfert H1–H5 et H6–H8 sont déduites des équations textuelles ; le câblage exact des blocs est décrit tel que déduit.
- **Figures 4–13 et annexe 3** : images sans texte ; aucune donnée chiffrée n'en a été extraite.
- **Textes avec artefacts OCR** (ex. « Fsol = mꞏg – 2 Fw », « ωw(t) = kr·ωm(t) ») : interprétés de façon standard et cohérente avec le reste de l'énoncé.

## Conformité formelle

- En-têtes exacts (`· Corrigé` / `· Corrigé guidé`), mention non officielle et signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée` en tête des deux fichiers.
- Gabarit à questions : `### Q<n>` puis `#### Solution` pour chacune des 41 questions, dans le brut et le guide ; le guide ajoute 1 à 3 `> [!INDICATION]` graduées avant chaque solution, des rappels de cours par partie et des blocs `[!METHODE]`/`[!PIEGE]` ; taille du guide ≈ 1,3 × celle du brut (≥ 1,2× requis).
- LaTeX : pas de `\begin{align}`, `\newcommand` ni TikZ ; matrices en `pmatrix` si besoin ; `$$` par paires ; **une seule relation par ligne** de bloc `$$…$$` ; pas de chaînes de relations séparées par virgules ou `\quad` sur une ligne.
- Aucun caractère de contrôle ; UTF-8, français, sans emoji ; aucun bloc `[!INDICATION]` dans le brut.
- Fichiers produits : exactement trois (brut, guide, revue), sans `meta.json`.

## Questions non traitées par la source

Aucune : les 41 questions du sujet sont traitées. Les seules réponses non chiffrées sont les lectures graphiques sur DR (Q10 placement exact des flèches, Q11 instant d'alarme, Q29 valeur de Kp), imposées par l'absence d'OCR — méthode complète fournie à la place.
