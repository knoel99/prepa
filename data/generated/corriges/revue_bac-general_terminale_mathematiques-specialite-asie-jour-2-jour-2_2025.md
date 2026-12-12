# Revue — Bac général Terminale — Mathématiques (spécialité) — Asie jour 2, jour 2 2025

Les deux corrigés ont été rédigés à partir des sept pages de `sujet.txt`, épreuve 25-MATJ2JA1. Les passages graphiques ont été vérifiés dans le `sujet.pdf` du même dossier.

## Limites de l’extraction texte

- **Exercice 1, A.1 et A.3, pages 2 et 3.** L’extraction a perdu les barres de complément et les traits de l’arbre. Le PDF permet d’identifier les conditions $M$ et $\overline M$ en A.1, puis les deux issues $T$ et $\overline T$ dans chacune des branches en A.3. Les poids se déduisent des données de l’énoncé et des compléments à $1$. L’arbre adapté en B.1 reprend la même structure.
- **Exercice 4, A.1, page 6.** L’extraction conserve les graduations et la lettre $A$. Le tracé se lit dans le PDF local. L’horizontale d’ordonnée $40$ recoupe la branche décroissante vers $3{,}8$ minutes. Le modèle de la partie B donne $\alpha\approx 3{,}8076$ minutes, ce qui confirme la lecture.

## Vérifications mathématiques

- **Exercice 1.** Les valeurs exactes $0{,}35964$ et $0{,}36284$ donnent $P_T(M)=\frac{8\,991}{9\,071}$. La borne $\frac{95}{1\,094}$ correspond à l’égalité avec $0{,}95$, ce qui l’exclut de l’intervalle de fiabilité. Les probabilités pour $n=10$ et $n=11$ sont respectivement d’environ $0{,}988$ et $0{,}993$, de part et d’autre du seuil.
- **Exercice 2.** Les affectations dans la boucle calculent $w_{n+1}$ avec $u_n$. Le code de chaque version a été testé des rangs 0 à 100 et comparé aux valeurs des récurrences calculées en fractions exactes. La formule de $w_n$ a retrouvé le terme initial et la relation de récurrence. L’encadrement donné justifie la limite de son terme en $n\left(\frac12\right)^n$.
- **Exercice 3.** Le paramètre $t=6$ donne bien $H$ sur $(d)$ et les coordonnées de $H$ vérifient l’équation de $P$. L’angle vaut environ $24{,}3045^\circ$. La soustraction des deux équations après mise à l’échelle donne $7y=0$. Le point $J$ appartient à $(CD)$ et le produit scalaire de $\overrightarrow{HJ}$ avec $\overrightarrow{CD}$ vaut zéro.
- **Exercice 4.** Le tableau comprend les trois images aux bornes et au maximum. Les images de $3{,}80$ et $3{,}81$ encadrent $40$ sur la branche décroissante. L’intégrale obtenue par parties vaut exactement $320-800\mathrm e^{-2}$, ce que confirme l’évaluation d’une primitive. Après division par $4$, la moyenne s’arrondit à $53\ ^\circ\mathrm C$.

## Vérifications de forme

Chaque version contient 34 solutions dans l’ordre du sujet, avec les repères originaux indiqués sous les titres Q1 à Q34. Le guide comporte 49 indications et mesure environ 2,4 fois la longueur du brut en caractères. Les en-têtes, les sections requises, l’encodage UTF-8, les délimiteurs mathématiques et la présence d’une seule relation par ligne de formule affichée ont été contrôlés. Toutes les formules des deux corrigés ont été rendues par KaTeX en mode strict.
