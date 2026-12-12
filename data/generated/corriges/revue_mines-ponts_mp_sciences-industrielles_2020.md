# Revue — Mines-Ponts MP — Sciences industrielles 2020

Le corrigé est établi à partir du fichier texte `data/sources/annales/mines-ponts_mp_sciences-industrielles_2020/sujet.txt` (extraction sans OCR de l'énoncé de 16 pages et du fascicule d'annexes de 3 pages). Aucun rapport de jury ni aucune copie de référence n'ont été fournis. Les **28 questions** du sujet ont une solution dans chacune des deux versions (brut et guidé), dans la numérotation Q1–Q28 adoptée : les encadrés du sujet n'étant pas numérotés dans l'extraction, la numérotation suit strictement l'ordre des questions dans le texte (Q1–Q7 en partie II, Q8–Q23 en partie III, Q24–Q28 en partie IV).

## Limites de lecture

- **Annexe 1 (paramétrage, points A, D, I, J, K, L)** : image non OCRisée. Conséquence sur Q2–Q5 : les signes des relations $\delta x_1 + \delta y_1 = R_P\theta_1$ et $\delta x_2 + \delta y_2 = R_P\theta_2$ dépendent des conventions de sens positif de l'annexe 1 ; la structure (somme des brins, demi-somme/demi-différence en Q4) est déduite des contraintes écrites dans le texte, et la conclusion physique de Q5 (mêmes sens des moteurs = déplacement longitudinal) est robuste.
- **Figure 5 (diagramme d'états), tableau 3, figure 6 (algorigramme), figure R2** : images. Q1 : chronogramme type donné, conclusion déductible du tableau 2 (exigences Id.1221/Id.1222). La référence « 1.2.2.1 » de l'énoncé (lecture OCR) est interprétée comme les exigences Id.1221/Id.1222 du tableau 2 et l'exigence Id 1.2.2 « Mise en sécurité » de la figure 4. Q6–Q7 : trajectoires décrites (axes + diagonales à 45°) ; la table des huit directions est déduite de Q4/Q5 et des états autorisés des moteurs (bloqué ou ±v de même valeur absolue).
- **Figure 12 (lieu des pôles de H(p))** : image. Q11 : seul l'argument du pôle dominant est retenu (un pôle réel proche de l'origine, deux pôles de partie réelle très négative) ; la forme du premier ordre en découle. Aucune position de pôle chiffrée n'est inventée.
- **Figures R1–R4 (document-réponses)** : images. Q1 (chronogramme à compléter sur R1), Q17 (valeurs de Kcor proposées sur R3), Q18–Q23 (valeurs numériques de $K_{bo}$ et $\tau$, tracés asymptotiques, marges $M_G$, $M_\varphi$ sur R4) : méthodes données, formules symboliques établies pour la structure $H_{bo_\theta}(p) = K_{bo}/[p(1+\tau p)]$ déduite du schéma-blocs de la figure 14 (boucle tachymétrique fermée de gain statique 1, intégrateur $1/p$) ; les valeurs numériques sont explicitement renvoyées à la lecture de R3/R4. Aucune valeur numérique inventée.
- **Figure 19 (surface $M_{32} = f(dv_x/dt, dv_z/dt)$)** : image. Q27 : seules les graduations du texte sont exploitables ($|M_{32}| \leq 1{,}5$ N·m, accélérations extrêmes $\pm 10$ m·s⁻²) ; le coin exact (combinaison de signes) n'est pas lisible → réponse : $|M_{32}|_{max} = 1{,}5$ N·m aux coins du domaine.
- **OCR du texte** : « L bjec if de ce e a ie e » lu « L'objectif de cette partie est », « ld.1221/ld.1222 » lu « Id.1221/Id.1222 », « 1.2.2.1 » traité comme ci-dessus, notations $\theta_1, \theta_2, u_i, u_x, u_y$ restituées.

## Conventions et points vérifiés

- **Q4/Q5** : cohérence avec la cinématique d'une transmission à courroie type CoreXY (mêmes sens → déplacement selon x, sens opposés → selon y) ; le facteur 1/2 vient de la combinaison des deux relations de Q2.
- **Q10** : H(p) du 3e ordre, cohérent avec les trois pôles de la figure 12 ; coefficients $a_0$ à $a_3$ recalculés et homogènes (unités SI) ; la masse $M_t$ et le frottement $f_2$ sont bien ramenés à l'axe moteur par $R_P^2$.
- **Q12** : $K_a$ et $\tau_a$ indépendants de $K_{eq}$, cohérents avec l'inertie ramenée $J_R + M_tR_P^2$ et le frottement ramené $f_1 + f_2R_P^2$.
- **Q13/Q14** : $K_{pos} = 2000/2\pi$ pt/rad cohérent avec $N_{pas} = 2000$ pas/tour ; $K_a = K_{pos}/R_P \approx 6{,}37\times10^4$ pt/m ; un pas = 0,016 mm < 0,05 mm.
- **Q15–Q17** : erreur statique $1/(1+K_bK_m)$ non nulle avec un gain seul → PI (classe 1) ; le critère $t_{5\%} \leq 30$ ms est appliqué à la bande ±5 % de 20 rad/s.
- **Q20** : $z_{cor} = 1/(2\sqrt{K_{cor}K_{bo}\tau}) \geq 1 \iff K_{cor} \leq 1/(4K_{bo}\tau)$.
- **Q26** : signe de $M_{32}$ vérifié en statique ($M_{32} = g\sum m_i x_i$ au repos, cohérent avec le moment du poids transmis par l'encastrement) ; $L_{32} = N_{32} = 0$ utilisés en Q28.
- **Q28** : $f_v \approx 0{,}12$ (et $\leq 0{,}22$ en majorant $Z_{32}$ à 20 N) < 1 → conclusion robuste.

## Compteurs

erreurs_majeures: 0

erreurs_mineures: 0

questions_non_traitees_source: 0
