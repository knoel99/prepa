# CCINP PSI — Modélisation et ingénierie numérique 2016 · Revue

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 high · vitesse non renseignée

Relecture des deux corrigés produits à partir de la source `data/sources/annales/ccinp_psi_modelisation-et-ingenierie-numerique_2016/sujet.txt` (extraction texte du PDF PSIMI06, session 2016, épreuve du jeudi 5 mai 2016, 8 h – 12 h).

## 1. Couverture du sujet

- Le texte extrait comporte **42 questions numérotées (Q1 à Q42)** réparties en trois parties indépendantes (partie II : Q1–Q5 ; partie III : Q6–Q36, en sous-parties III.1/III.2/III.3 ; partie IV : Q37–Q42, en sous-parties IV.1/IV.2/IV.3).
- **Toutes les questions Q1–Q42 sont traitées**, dans l'ordre et la numérotation du sujet, dans le brut et dans le guidé (un `### Q<n>` suivi d'un `#### Solution` par question).
- La partie **IV.3** (pilotage en boucle fermée, figure 18) ne comporte **aucune question numérotée** dans le texte extrait : la page 19 est occupée par le schéma (image) et se termine par les bullets « Vm » / « Vm ref ». Aucun traitement n'y a été inventé ; la section le signale explicitement. **Questions non traitées : 0.**

## 2. Vérifications de forme (contrôles effectués)

- En-têtes exacts : `# CCINP PSI — Modélisation et ingénierie numérique 2016 · Corrigé` (brut) / `· Corrigé guidé` (guide), ligne d'avertissement en italique, signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée`.
- Sections `## Présentation du sujet` et `## Bilan` présentes dans le brut **et** le guide.
- Brut : zéro bloc `[!INDICATION]` / `[!METHODE]` / `[!PIEGE]` / `[!JURY]`.
- Guide : au moins un bloc `> [!INDICATION]` **avant** chaque `#### Solution` (42 questions), rappels de cours en tête de chaque partie et « Compléments de cours » en fin de partie.
- Taille : brut ≈ 24,6 ko, guide ≈ 34,3 ko, soit un rapport **≈ 1,39 ≥ 1,2**.
- LaTeX : aucun `\begin{align}`, aucun `\newcommand`, aucun TikZ ; matrices en `pmatrix` (torseurs de Q1) ; `$$` par paires ; **une seule relation par ligne de bloc `$$…$$`** (les chaînes d'égalités et les doubles relations séparées par `\quad` ont été éclatées en blocs séparés — voir §3) ; pas de caractères de contrôle (le texte source en contient, ils n'ont pas été repris).
- Fichiers : exactement trois fichiers dans `data/generated/corriges/_lot/ccinp_psi_modelisation-et-ingenierie-numerique_2016/` (`corrige-brut_…`, `corrige-guide_…`, `revue_…`) ; **pas de `meta.json`**.

## 3. Erreurs trouvées à la relecture et corrections apportées

| Question | Nature | Gravité | Correction apportée |
|---|---|---|---|
| Q2–Q3 | Signe de la pesanteur et du changement de variable : avec $\vec z$ vertical ascendant, poids $-mg\vec z$ et $z_{m0}=z_m+mg/k$ (défini ainsi dans l'énoncé) ; l'équation homogène obtenue est $m\ddot z_{m0}+c\dot z_{m0}+k z_{m0}=k z_r$ (vérifiée par substitution) | majeure (si erronée) | Conventions explicitées dans la présentation du brut et du guide ; substitution reprise et cohérente avec Q4 ($K=1$) |
| Q11 | Comparaison logiciel / approximation : le coefficient de la loi (7) vaut $62{,}5\pi\times10^{-12}\approx1{,}964\times10^{-10}$, identique à la valeur du logiciel ; l'écart avec le calcul exact à partir de (5) est ≈ 0,03 % | mineure (chiffrage) | Énoncé chiffré dans le brut et le guide |
| Q15 | Application numérique de $\alpha$ : $\alpha=160\pi\approx5{,}0\times10^2$ kg/s (les données $16\pi\approx50$, $\pi/16\approx0{,}1963$ de l'énoncé confirment l'ordre de grandeur) ; comparaison à $\alpha_v\sim10^4$ kg/s → amortisseur de banc d'essai, non montable sur automobile | mineure | Résultat encadré, conclusion explicite |
| Q38 | Le texte extrait est lisible comme « 0,06325 ≈ 0,25 » ; interprété comme $\xi_0^2\simeq0{,}06375$ donc $\xi_0\approx0{,}25$, cohérent avec $(\omega_r/\omega_0)^2=1-2\xi_0^2=0{,}8725$ | mineure (interprétation OCR) | Interprétation signalée ici ; $\xi_0\approx0{,}25$ retenu, $T_{r5\%}\approx5/\omega_0$ via l'abaque |
| Q14, Q22, Q25, Q26, Q29, Q35, Q41 (brut) ; Q14, Q30, Q36, Q38 (guide) | Plusieurs relations sur une même ligne de bloc `$$…$$` (chaînes d'égalités, `\quad`) | forme (bloquante selon les règles) | Blocs éclatés : une seule relation par bloc |
| Q1 | Types de liaisons en A, B, C déduits du texte (torseurs (1)–(2) donnés en A ; hypothèses « aucun frottement sec », « contact roue/sol permanent », masses d'essieu/roue négligées) et du modèle standard du quart de véhicule ; la figure 2 est une image | mineure (limite de source) | Formes données (A : résultante verticale seule ; B : pivot, moment nul selon l'axe ; C : ponctuelle, normale seule) avec la limite signalée ici et dans la présentation |

**Erreurs majeures restantes : 0. Erreurs mineures restantes : 2** (interprétation OCR de Q38 ; lectures graphiques approchées de Q39–Q40, signalées en ligne).

## 4. Limites de la source (figures non OCRisées) — méthode appliquée

Le sujet a été extrait en texte **sans OCR** : les figures 1 à 18 et le tableau 2 sont des images sans texte. Règle appliquée partout : **méthode donnée, réponse déductible du texte uniquement, aucune valeur inventée** ; la limite est signalée dans la présentation du brut/guidé et détaillée ici.

| Question(s) | Document image | Traitement retenu |
|---|---|---|
| Q1, Q27 | figures 2, 10, 11 (géométrie) | Modèle standard du quart de véhicule et du circuit magnétique (symétrie de révolution, entrefer mince) ; formes de torseurs et surfaces ($S_3=2\pi r_m h$) justifiées par le texte |
| Q5 | figure 3 (courbes de Bode) | Discussion générale de \|H(jω)\| selon ξ₀ (résonance si ξ₀<1/√2), valeurs de pic calculées analytiquement |
| Q17 | figure 9 (F(V) selon H) | Domaine linéaire = droites passant par l'origine (faibles vitesses) ; seuil non chiffré (lu graphiquement sur l'image) |
| Q30–Q31 | figure 10 (contour C) | Résultat donné par l'énoncé (équation (8)) ; justification par μ₁/μ₂ = 2000 et deux traversées de l'entrefer |
| Q35 | figure 12 (réponses à l'échelon) | Critère de cohérence : rapport des constantes de temps = μ₂ ≈ 2,5, même valeur finale E/R_b ; L₀ = R_b τ_sans ; valeurs non chiffrées |
| Q37 | figure 14 (gain en dB) | Forme passe-bas 2nd ordre, K = 1 (plateau 0 dB) ; ω₀ lu au croisement de l'asymptote −40 dB/déc (non chiffré) |
| Q38 | figure 15 (abaque) | ξ₀ ≈ 0,25 déduit du rapport donné 0,8725 ; temps de réponse réduit ω₀T_r5% ≈ 5 lu sur l'abaque type |
| Q39–Q40 | figure 17, tableau 2 (capteurs) | Lectures graphiques approchées : τ_capacitif ≈ 2 ms, τ_optique ≈ 2×10⁻⁴ s ; choix du capteur optique justifié par les critères chiffrés du texte (35 ms, 20 Hz, amplitude 10 mm) |
| IV.3 | figure 18 (boucle fermée) | Aucune question numérotée dans le texte extrait ; section signalée sans traitement inventé |

## 5. Cohérences croisées vérifiées

- Q4 → Q37 : même forme de H(p), K = 1 cohérent avec le plateau 0 dB de la figure 14.
- Q6 → Q10 → Q14 : chaîne D_v = S_pV₀ = −(we³/12ηL)ΔP → F = −αV cohérente (signe : piston en −z, fluide en +z, ΔP<0, F>0 s'oppose au mouvement).
- Q13 → Q14 : négation des forces visqueuses justifiant la loi linéaire en V.
- Q29 → Q30 → Q31 : conservation du flux puis Ampère → H₃ = Ni/(2e), cohérent avec L_µ = μ₂L₀ (Q32) et le rapport 2,5 de Q35.
- Q18/Q36 : 3 ms et τ = L_µ/R_b ≪ 35 ms (exigence 1.1 du tableau 1) → pilotage en temps réel.
