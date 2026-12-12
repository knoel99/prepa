# Revue — relecture du corrigé mines-ponts_mp_physique-2_2022

Périmètre : relecture des deux corrigés produits (`corrige-brut_...md`, `corrige-guide_...md`) à partir du sujet extrait `data/sources/annales/mines-ponts_mp_physique-2_2022/sujet.txt`, selon `docs/CORRIGES.md`. Aucun méta.json n'a été produit (hors consigne pour ce lot).

## Vérifications de forme (OK)

- En-têtes exacts : `# Mines-Ponts MP — Physique 2 2022 · Corrigé` (brut) et `· Corrigé guidé` (guide), suivis de la ligne d'avertissement en italique et de la signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée`.
- Sections `## Présentation du sujet` et `## Bilan` présentes dans le brut et dans le guide ; parties en `## Partie I/II/III — …` ; questions en `### Q1` … `### Q20` suivies chacune de `#### Solution` (20 solutions dans chaque fichier, numérotation exacte du sujet, aucune question sautée).
- Guide : au moins une indication `> [!INDICATION]` avant chaque `#### Solution` (1 à 3 indications graduées par question), blocs `> [!METHODE]` / `> [!PIEGE]`, rappels de cours en tête de chaque partie et compléments de cours en fin de partie. Aucun encadré pédagogique dans le brut.
- Taille : brut ≈ 25,5 Ko, guide ≈ 35,6 Ko, soit un rapport ≈ 1,39 ≥ 1,2.
- LaTeX : pas de `\begin{align}`, pas de `\newcommand`, pas de TikZ ; aucune matrice utilisée (pmatrix non nécessaire) ; `$$` par paires, une seule relation par bloc `$$…$$` (pas de relations enchaînées par `\quad` ou des virgules sur une même ligne) ; `\boxed{…}` pour les résultats encadrés ; aucun caractère de contrôle dans les fichiers.
- Trois fichiers exactement dans `data/generated/corriges/_lot/mines-ponts_mp_physique-2_2022/` : `corrige-brut_mines-ponts_mp_physique-2_2022.md`, `corrige-guide_mines-ponts_mp_physique-2_2022.md`, `revue_mines-ponts_mp_physique-2_2022.md`. Pas de `meta.json`.

## Erreurs et limites de la source, corrections apportées

| Question | Nature | Gravité | Traitement |
|---|---|---|---|
| Q3 | Formule de l'énoncé illisible (extraction OCR dégradée de $G(n)$) | Majeure si recopiée telle quelle | Formule reconstruite : $p = 8$, $G(n) = 1 + 2\sum_{k=1}^{n-1} 1/\sin(\pi k/2n)$, puis **validée** sur la valeur donnée par l'énoncé $G(3) \approx 38/(3\sqrt{3}) \approx 7{,}31$ (on retrouve $5 + 4/\sqrt{3} \approx 7{,}31$). |
| Q11 | Figure 5 (mesures $h(m)$) et figure 9 du formulaire (graphe de $\ln x$) : images sans données textuelles | Mineure (méthode complète) | Réponse déductible donnée : compatibilité = droite de pente $1/3$ en log-log ; $k = mg\ell_0^2/(8h^3)$, $E = mg\ell_0^3/(8\pi a^2h^3)$ avec $S_0 = \pi a^2 \approx 7{,}9\times10^{-11}$ m². La valeur numérique de $E$ nécessite un point $(m,h)$ lu sur l'image : non inventée, limite signalée ici et dans les deux corrigés. |
| Q14 | Extraction indiquant « E = 10 MPa » pour le module de Young d'un filament de soie | Modérée | Calcul mené avec $E = 10$ GPa, seule valeur cohérente avec la soie (partie III : $E = 6{,}0$ GPa pour *Nephila pilipes*) et avec la question (cohérence ~cm). Avec 10 GPa : $N \approx 2{,}9\times10^5$, $d = 2a\sqrt{N} \approx 5$ mm. Avec 10 MPa littéral : $d \approx 17$ cm, incohérent avec « de l'ordre du centimètre ». Choix explicité entre parenthèses dans le brut et le guide. |
| Q2 | Signe de $\sigma$ non discuté dans l'extraction | Mineure | Précisé : champ vers le sol ⇒ sol chargé négativement, $\sigma \approx -1$ nC/m². |
| Q5 | Signe de $q$ | Mineure | Précisé : lévitation ⇒ force ascendante sur les charges ⇒ $q < 0$ ; condition d'équilibre écrite en valeur absolue, $|q| \approx 1{,}1$ nC. |
| Q20 | Signe de l'équation (2) de la corde raide (OCR) | Modérée | L'équation retenue $\mu\partial^2_tz - T\partial^2_xz + \frac{E\pi a^4}{4}\partial^4_xz = 0$ est la seule dont la dispersion $\omega^2 = \frac{T}{\mu}k^2 + \frac{E\pi a^4}{4\mu}k^4$ redonne la formule (3) de l'énoncé $f_n = \frac{nc}{2\ell}\sqrt{1+Bn^2}$ ; cohérent avec $B = \pi^3Ea^4/(4T\ell^2) > 0$. |
| Fig. 2, 3, 4, 6, 7, 8 | Schémas de l'énoncé (cône de fils, coin, fil en V, toile, pendule, corde) non OCRisés | Mineure | Géométries décrites en texte dans les solutions ; aucune donnée numérique inventée. |
| Divers | Caractères OCR parasites dans le sujet (α, θ, ε, ℓ, flèches) | Mineure | Notation LaTeX propre rétablie partout ($\alpha$, $\theta$, $\varepsilon$, $\ell$, $\vec{\cdot}$). |

## Contrôles numériques refaits (OK)

- Q1 : $m \approx 3\times10^{-5}$ kg, $mg \approx 3\times10^{-4}$ N (gamme 2–7 mm : $4\times10^{-5}$ à $2\times10^{-3}$ N).
- Q2 : $\sigma = \varepsilon_0E_0 \approx 1{,}1\times10^{-9}$ C/m² ; $U_{\text{modèle}} = 7{,}2$ MV vs 360 kV (facteur 20 ; champ moyen réel 6 V/m).
- Q3 : $G(3) = 5 + 4/\sqrt{3} \approx 7{,}31 \approx 38/(3\sqrt{3})$ ✓ ; $U = nq^2G(n)/(8\pi\varepsilon_0L\sin\alpha)$.
- Q4 : $\omega^2 = q^2G(n)/(4\pi\varepsilon_0mL^3)$, $T = 2\pi\sqrt{4\pi\varepsilon_0mL^3/(q^2G(n))}$ ; équilibre $\alpha = \pi/2$ stable.
- Q5 : $\tan\alpha\sin^2\alpha = |q|G(n)/(16\pi\varepsilon_0E_0L^2)$ ; $\alpha = 30°$, $n=3$, $L=1$ m ⇒ $|q| \approx 1{,}1\times10^{-9}$ C.
- Q6 : $f = |q|E_0 \approx 1{,}2\times10^{-7}$ N/fil ; $N_{\min} = mg/f \approx 330$ fils.
- Q8 : $|\vec E| = \frac{\pi|a|}{\varphi}r^{\pi/\varphi-1}$, divergence si $\varphi > \pi$ ✓.
- Q10 : $h = (mg\ell_0^3/(8ES_0))^{1/3}$ ✓ (pente 1/3 en log-log).
- Q12 : $\ell = v_{\max}^2/a_{\max} \approx 1{,}1\times10^{-2}$ m ; $k \approx 0{,}50$ N/m ; $P_{\max} = ma_{\max}v_{\max} \approx 1{,}7\times10^{-2}$ W ; $m_{\text{muscle}} \approx 5\times10^{-5}$ kg ≈ 50 µg ≪ 7 mg.
- Q13 : $T_{\max} = 3mg = 2250$ N.
- Q14 : $N \geq T_{\max}/(0{,}01E\pi a^2) \approx 2{,}9\times10^5$ ; $d = 2a\sqrt{N} \approx 5$ mm.
- Q19 : $T = 4\ell^2f^2\mu \approx 30$ N > $T_e \approx 10$ N.
- Q20 : $B = \pi^3Ea^4/(4T\ell^2)$ ; $B_{\text{araignée}}/B_{\text{classique}} = (6{,}0/2{,}5)(350/400)^4 \approx 1{,}4$.

## Conclusion

Les 20 questions sont traitées dans l'ordre, avec les résultats encadrés et les applications numériques refaites. Deux limites de la source textuelle sont signalées sans invention : la figure 5 (Q11, valeur numérique de $E$) et la lecture « 10 MPa » de Q14 (calcul retenu : 10 GPa). Aucun bloc pédagogique dans le brut, indications graduées présentes dans le guide, rapport de taille guide/brut ≈ 1,39.
