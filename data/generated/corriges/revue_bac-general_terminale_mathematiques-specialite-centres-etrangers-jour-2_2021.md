# Bac général Terminale — Mathématiques (spécialité) — Centres étrangers, jour 2 2021 · Revue

## Périmètre de la relecture

Les deux corrigés ont été rédigés à partir du sujet `sujet.txt` de l’épreuve 21-MATJ2G11, lu intégralement de la page 1 à la page 9. Le `sujet.pdf` du même dossier a servi à vérifier les éléments que l’extraction texte restitue mal. La relecture porte sur cette rédaction originale.

Les deux versions traitent les trois exercices communs et les deux options. Elles rappellent que le candidat choisit une seule option. Chaque corrigé comporte 48 solutions, réparties entre l’exercice 1 (5), l’exercice 2 (13), l’exercice 3 (11), l’option A (8) et l’option B (11). Les numéros reprennent à chaque partie et les sous-questions lettrées conservent leur repère, par exemple `Q3.a`. Le repère `Q1` de l’option A, partie C, désigne la consigne unique, sans numéro dans le sujet.

## Limites de l’extraction texte

| Repère | Limite de `sujet.txt` | Vérification et traitement |
| :--- | :--- | :--- |
| Exercice 1, Q1 et Q2, page 2 | Numérateurs séparés de leur dénominateur par la mise en page. | Le PDF confirme le terme $-3/x$ dans $g$ et la fraction $3n/(n+2)$ dans $v_n$. |
| Exercice 3, partie A, page 6 | Le dessin du cube et de la droite $(d)$ est absent de l’extraction. | Le repère et la construction écrite des points suffisent pour calculer les coordonnées, le paramétrage et les intersections. Le dessin local confirme la disposition des sommets. |
| Exercice B, partie A, Q1, page 8 | Le graphique de la courbe et de la tangente est absent de l’extraction. L’expression de $f$ donne alors l’ordonnée et la pente en fonction de $a$ et $b$, encore inconnus. | Sur le PDF local, le point de tangence est $(0\,;\,3)$ et la tangente passe par $(1\,;\,1)$. Les corrigés donnent la méthode de lecture et calculent la pente sur ces deux points. On lit ainsi $f(0)=3$ et $f'(0)=-2$. |

## Vérifications mathématiques

- **Exercice 1.** Les réponses vérifiées sont a, b, c, b et b. Le calcul binomial donne $0{,}111476736$ avant arrondi. Le temps maximal du dernier item vaut environ $7{,}84$ heures au débit donné. Le brut donne les réponses conformément à la consigne du QCM. Le guidé en expose les calculs.
- **Exercice 2.** La récurrence et la formule explicite donnent les mêmes effectifs autour du seuil, avec $u_{67}\approx11\,998{,}87$ et $u_{68}\approx12\,008{,}89$. Le test `u <= 12000` fait poursuivre la boucle tant que le seuil strict est à franchir. Dans le modèle continu, $f(70)=12\,000$ exactement. La solution précise le dépassement pour $x>70$ et le premier relevé au rang entier $71$.
- **Exercice 3.** Les vecteurs $\overrightarrow{FJ}$ et $\overrightarrow{KL}$ sont égaux et les côtés issus de $F$ sont non colinéaires sur tout l’intervalle. Les carrés des longueurs des côtés consécutifs s’égalisent uniquement pour $a=\frac23$. À cette valeur, le produit scalaire des vecteurs issus de $F$ vaut $\frac19$, ce qui exclut un carré.
- **Option A.** Le calcul suit l’hypothèse implicite du sujet d’un test groupé positif exactement lorsqu’au moins une personne est malade. L’inégalité sur l’espérance exprime un gain moyen. Les signes opposés aux abscisses $87$ et $87{,}1$ donnent le dernier entier admissible, $87$. Le contrôle direct du produit $n\times0{,}95^n$ aux rangs $87$ et $88$ confirme le franchissement.
- **Option B.** La lecture graphique conduit à $b=2$ puis à $a=-1$. La substitution de $g$ dans l’équation valide la solution particulière. La différence avec $g$ vérifie l’équation homogène, ce qui justifie toute la famille proposée. La forme factorisée de $g'$ donne bien une dérivée strictement positive sur l’intervalle demandé.

## Vérifications de forme

Les titres, la mention non officielle, la signature et les sections imposées figurent dans les deux corrigés. Le guidé comporte 53 indications placées avant les solutions. Il mesure environ 2,32 fois la taille du brut en octets.

Les délimiteurs mathématiques sont appariés et chaque ligne de formule en bloc contient au plus une relation. Les 45 blocs du brut et les 71 blocs du guidé, ainsi que les formules en ligne, ont été contrôlés avec KaTeX. Les fichiers sont en UTF-8 et les seuls caractères de contrôle sont les sauts de ligne. Le dossier contient les trois fichiers Markdown demandés.
