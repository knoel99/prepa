# Revue — Mines-Ponts MP — Sciences industrielles 2016

## Périmètre

Les 22 questions du sujet (Q1 à Q22, cinq parties) figurent dans les deux versions (brut et guidé), dans la numérotation exacte du sujet. La source disponible est l'extraction textuelle du sujet, de ses annexes et du document réponse. Aucun rapport de jury, corrigé officiel ou jeu de valeurs des courbes n'est fourni.

## Questions limitées par la source

| Questions | Élément manquant (image non OCRisée) | Résultat conservé |
|---|---|---|
| Q3 | Valeur numérique de la masse totale $M$ (diagramme de définition de blocs, annexe 2 figure 2) | Formule $C_{m01} = Mgl\sin\alpha_1\sin\alpha_2\sin\theta_1$ et application numérique en fonction de $M$ : $C_{m01} \approx -0{,}306\,M$ N·m |
| Q4 | Couple maximal admissible du moteur M1 (annexe 2 figure 2) et valeur de l'exigence 1.1.1 (annexe 1 figure 2) | Critère de validation posé : $C_{\text{exigence}} \le |C_{m01}| \le C_{\max,M1}$ ; comparaison chiffrée non restituable |
| Q5 | Schéma-blocs à compléter du document réponse | Schéma-blocs décrit en bloc texte ; $K_a = K_c/K_r$ déduit du texte |
| Q7 | Rapport de réduction $K_r$ (annexe 2 figure 2) et valeur de l'exigence 1.1.2 (annexe 1 figure 2) | Précision codeur calculée : $\Delta\theta_m = 2\pi/2048 \approx 0{,}176^\circ$ ; critère $\Delta\theta_1 = K_r\Delta\theta_m \le$ exigence 1.1.2 |
| Q8 | Schéma cinématique minimal de l'annexe 5 | Chaînage fondé sur les hypothèses textuelles (courroie, pignons 1:1, galets roulant sur la pince) : $v = r\frac{R_i}{R_e}R_g\omega_m$, $z = r\frac{R_i}{R_e}R_g\theta_m$. Lecture retenue : galets solidaires de l'arbre du second pignon ($\omega_g = \omega_e$) ; si le schéma montre un engrènement pignon-galet, la relation devient $v = rR_i\omega_m$ — la méthode (égalité des vitesses à chaque contact) reste la même |
| Q12 | Schéma-blocs du document réponse | Compensation décrite en bloc texte : ajout de $C_{comp}(p) = C_{p0}/p$ au sommateur d'entrée du bloc $1/(Jp^2)$ |
| Q13 | Figure 3 (schéma-blocs à retour unitaire) | Blocs identifiés d'après le texte : $H_1 = 1/(Jp)$, $H_2 = 1/p$, $H_3 = K_{C\theta}$ ; la numérotation exacte des blocs du DR (image) peut différer, l'ensemble et la FTBO $K_{C\theta}/(Jp^2)$ sont identiques |
| Q19 | Courbes de réponse fréquentielle du document réponse et abaques 1 et 2 | Méthode de réglage décrite (marges, dépassement, $T_{r5\%}$, exigences 1.2.1.1–1.2.1.4) avec les formules analytiques en $K_i$ ; valeur numérique de $K_i$ non restituable |
| Q20 | Tableau et courbes du document réponse | Allure de la réponse indicielle décrite (dépassement $D\%$, $T_{r5\%}$, valeur finale $C_{c0}$, erreur statique nulle) ; valeurs numériques non restituables |
| Q21 | Courbes enregistrées de position et d'effort (document réponse) | Relevés définis par le texte : valeur moyenne $-0{,}5$ N, fréquence $0{,}25$ Hz (période 4 s), absence de position désirée (asservissement en effort) ; amplitudes non chiffrées |

## Points vérifiés et réserves d'interprétation

- **Q3 :** le signe de $C_{m01}$ est négatif ($\alpha_2 = -70^\circ$) : le moteur s'oppose à la pesanteur. La formule ne fait intervenir que les variables demandées ($g, l, M, \theta_1, \alpha_1, \alpha_2$), ce qui corrobore le paramétrage (la position de $G$ suivant $\vec{z_2}$ ne dépend de $\theta_2, \theta_3$ que si $\theta_1$ intervient — ici $\theta_2 = \theta_3 = 0$).
- **Q8–Q11 :** la constante $k' = rR_iR_g/R_e$ concentre toute la cinématique ; $J$, $C_e = kk'^2\theta_m$ ($K_{C\theta} = kk'^2$) et $C_p = m_4gk'$ en découlent par le TEC. La pesanteur ne travaille que sur la pince (4), les solides (1)–(3) étant fixes en phase de maintien.
- **Q13–Q16 :** la forme cible $H_{BO} = 1/(1+\tau p)^2$ n'est réalisable qu'avec le modèle où le couple de charge $C_e = K_{C\theta}\theta_m$ est explicitement retranché dans l'équation de mouvement (boucle tachymétrique comprise), ce qui donne $G(p) = K_{C\theta}/(Jp^2+Bp+K_{C\theta})$ ; l'identification fournit exactement $B = 2\sqrt{JK_{C\theta}}$ et $\tau = \sqrt{J/K_{C\theta}}$. Sans tachymétrie ($B=0$), la boucle est non amortie ($\xi = 0$), d'où le comportement oscillatoire de la Q14.
- **Q17–Q18 :** le PI rend la FTBO de classe 1 (erreur statique nulle en échelon) ; $T_i = \tau$ compense un pôle de la plante $1/(1+\tau p)^2$ et donne une FTBF du second ordre de pulsation $\omega_{0,BF} = \sqrt{K_i/\tau}$.
- **Q21–Q22 :** la fréquence des oscillations (0,25 Hz) est celle du respirateur ; l'hypothèse remise en cause est l'étude quasi statique (posée en partie 2), la raideur constante de l'organe étant une simplification associée.
- **Forme :** en-têtes, avertissement et signature conformes à la doctrine ; sections `## Présentation du sujet` et `## Bilan` présentes dans le brut et le guide ; questions en `### Q<n>` + `#### Solution` ; indications `> [!INDICATION]` graduées avant chaque solution dans le guide (aucune dans le brut) ; une seule relation par bloc `$$…$$` ; pas de `\begin{align}`, `\newcommand` ni TikZ ; pas de méta.json produit (hors périmètre demandé).

## Compteurs

Le compteur de source dénombre les questions dont **au moins un résultat demandé** ne peut pas être restitué avec l'extraction, même si la méthode et une partie de la réponse sont établies : Q3, Q4, Q7, Q19, Q20, Q21. Les questions Q5, Q8, Q12, Q13, appuyées sur des schémas images, sont traitées textuellement avec une hypothèse de lecture explicitée. Il ne s'agit pas de questions omises. Les deux autres compteurs décrivent les erreurs résiduelles identifiées à la relecture.

- erreurs_majeures : 0
- erreurs_mineures : 0
- questions_non_traitees_source : 6
