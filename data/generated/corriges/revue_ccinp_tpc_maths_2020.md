# Revue — CCINP TPC — Maths 2020

Rédaction originale à partir de l'extraction texte du sujet (`data/sources/annales/ccinp_tpc_maths_2020/sujet.txt`). Aucune copie antérieure ni aucun rapport de jury ne sont fournis. Les deux versions (brut et guidé) comportent les questions Q1 à Q25, dans la numérotation du sujet. Aucun fichier `meta.json` n'est produit (consigne du lot).

## Limites de la source

- **Extraction texte sans OCR fiable** : plusieurs formules du PDF ont perdu des exposants ou des signes (caractères de contrôle dans la source). Quatre points ont été restitués par cohérence interne avec les questions suivantes ; aucun contenu n'a été inventé au-delà de ces restitutions :
  1. **Dernière ligne de $M_a$ (exercice 1)** : la source affiche `-2a  -(4a+a)  -(2a+2)`. Restituée en $-2a^2$, $-(a^2+4a)$, $-(2a+2)$. Justification : Q3b exige que $-a$ soit racine (double) du polynôme caractéristique, ce qui impose $\chi_{M_a}(\lambda)=(\lambda+2)(\lambda+a)^2$, donc dernière ligne $(-2a^2,-(a^2+4a),-(2a+2))$ ; de plus Q6a exige $A=(-18,3,4)$ en dernière ligne, cohérent avec $a=-3$ ($-2\times9=-18$, $-(9-12)=3$, $-(-6+2)=4$).
  2. **En-tête de Q5** : la source affiche « cas $a\neq -2$ » mais le corps de la question dit explicitement $a\in\mathbb R\setminus\{2\}$. C'est $a\neq 2$ qui est retenu : c'est la condition sous laquelle $-a\neq\lambda=-2$ (Q5a) et sous laquelle $\det P=(a-2)^2\neq 0$ (Q5d).
  3. **Formule de Q13** : la source affiche des exposants $1^{n-1},2^{n-1},3^{n-1},4^{n-1}$ sur $5^{n-1}$ avec les coefficients $1,4,6,4$ et le vecteur $V_5$ non divisé. La formule retenue est $U_n=\frac{1}{5^{n-1}}V_1+\frac{4\cdot2^{n-1}}{5^{n-1}}V_2+\frac{6\cdot3^{n-1}}{5^{n-1}}V_3+\frac{4\cdot4^{n-1}}{5^{n-1}}V_4+V_5$. Justification : chaque $V_k$ est vecteur propre de $A_5$ pour la valeur propre $k/5$ (vérifié par le calcul direct), et $U_1=e_1=V_1+4V_2+6V_3+4V_4+V_5$ (coefficients binomiaux $\binom{4}{k-1}$) ; la récurrence de Q12 propage alors exactement ces coefficients.
  4. **Récurrence de Q15** : la source affiche `u_{n+1} = u_n + 1` avec `4` au-dessus de `5`. La récurrence retenue est $u_{n+1}=\frac45 u_n+1$. Justification : c'est la récurrence exacte du collecteur de coupons ($E(X_{n+1}\mid X_n)=\frac{N-1}{N}X_n+1$ avec $N=5$) ; elle seule admet un point fixe constant $\lambda$ (Q15b, $\lambda=5=N$) et elle est compatible avec Q9 ($u_2=E(X_2)=9/5$) et Q15d.
- **Q18 (graphe de $f$)** : aucune figure n'est lisible dans la source texte. La méthode (périodicité $2\pi$, imparité, valeurs aux sauts) et la réponse (tableau des valeurs sur $[-2\pi,2\pi]$ et schéma en bloc texte) sont données ; aucun tracé vectoriel n'est produit.
- **Q3c** : la distinction demandée « cas $a=2$ et $a\neq2$ » est respectée ; le cas $a=0$ (inclus dans $a\neq2$) est traité à part car le rang de $M_a+aI$ y change de statut.

## Vérifications effectuées

- **Q1–Q3** : $\det M_a=-2a^2$ recalculé ; $\chi_{M_a}=(\lambda+2)(\lambda+a)^2$ redéveloppé ; $M_aU=-2U$ vérifié composante par composante ; rang de $M_0$ et de $M_a+aI$ (relation de dépendance des lignes $L_3=-2aL_1-(a+2)L_2$) vérifiés.
- **Q4–Q5** : $\varepsilon_2=(0,1,-4)^T$ et $\varepsilon_3=(0,0,1)^T$ revérifiés par $f(\varepsilon_2)=-2\varepsilon_2+\varepsilon_1$ et $f(\varepsilon_3)=-2\varepsilon_3+\varepsilon_2$ ; $\det P=(a-2)^2$ recalculé ; $V=(1,-a,a^2)^T$ et $W=(0,1,-2a)^T$ revérifiés dans $(M_a+aI)V=0$ et $(M_a+aI)W=V$.
- **Q6** : $a=-3$ cohérent avec les trois coefficients de la dernière ligne ; $\det P=25$ ; $DN=ND=3E_{2,3}$, $N^2=0$, d'où $T^n$ avec le terme $n3^{n-1}$.
- **Q7–Q12** : $P(X_2=1)=1/N$, $E(X_2)=2-1/N$ ; récurrence Q10d testée pour $N=5$, $n=2$, $i=2$ (donne $4/5$) ; la matrice $A_5$ de Q12 retrouvée coefficient par coefficient à partir de Q11 et comparée à celle de l'énoncé (identique au dénominateur 5 près).
- **Q13–Q14** : $A_5V_k=\frac{k}{5}V_k$ vérifié pour $k=1,\dots,5$ ; décomposition de $e_1$ vérifiée composante par composante ; loi de Q14 testée en $n=1$ (seul $P(X_1=1)=1$), $n=2$ (retrouve Q8) et $n=3$ ($P(X_3=3)=12/25=5\cdot4\cdot3/125$, dénombrement direct).
- **Q15** : point fixe $\lambda=5$ ; $u_2=9/5=E(X_2)$ (compatibilité demandée, Q15d) ; limite 5.
- **Q16–Q21** : équivalence $\frac{1}{2k+1}\sim\frac{1}{2k}$ ; monotonie de $u_n,v_n$ par signes des différences ; $b_n=\frac{2(1-(-1)^n)}{n\pi}$ ; en $x=\pi/2$, $\sin((2p+1)\pi/2)=(-1)^p$, d'où $\sum\frac{(-1)^n}{2n+1}=\frac{\pi}{4}$.
- **Q22–Q25** : domination par la géométrique $\alpha^n$ ; DSE de $\frac{1}{1+x^2}$ et de $\arctan$ (rayon 1) ; $G(\alpha)=\frac{\arctan\sqrt\alpha}{\sqrt\alpha}$, cohérent avec $G(1)=\pi/4$ par continuité.

## Forme

- En-têtes conformes (`# CCINP TPC — Maths 2020 · Corrigé` / `· Corrigé guidé`, avertissement en italique, signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée`) ; sections `## Présentation du sujet` et `## Bilan` présentes dans les deux fichiers ; questions `### Q1` à `### Q25` suivies de `#### Solution` ; indications `> [!INDICATION]` avant chaque solution dans le guidé, avec compléments de cours après chaque exercice ; taille du guidé ≈ 1,56 × celle du brut (seuil : 1,2).
- LaTeX : aucun environnement ou macro interdit (align, newcommand, tikz) ; matrices en `pmatrix` ; blocs `$$…$$` par paires ; une seule relation par ligne de bloc. Aucun caractère de contrôle dans les trois fichiers.

## Compteurs

- erreurs_majeures : 0
- erreurs_mineures : 0
- questions_non_traitees_source : 0

Les 25 questions du sujet sont traitées dans les deux versions. Les quatre restitutions de formules liées à l'extraction texte sont documentées ci-dessus ; la figure de Q18 est la seule question sans support graphique dans la source, traitée en texte (méthode et réponse déductibles de l'énoncé).
