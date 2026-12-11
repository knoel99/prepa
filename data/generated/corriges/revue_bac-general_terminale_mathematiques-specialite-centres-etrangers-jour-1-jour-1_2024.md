# Revue — Bac général Terminale — Mathématiques (spécialité) — Centres étrangers jour 1, jour 1 2024

Corrigé original, rédigé directement à partir du sujet : il n'existe pas de copie IA source pour cette épreuve, donc aucune erreur de copie à reprendre. Le fichier `sujet.txt` a été lu en entier (pages 1 à 6, sujet 24-MATJ1G11), puis confronté à `sujet.pdf` (pages 2 à 6) pour les éléments perdus à l'extraction. Le baccalauréat ne publie pas de rapport de jury : aucun encadré `[!JURY]` n'a été écrit. Seule la consigne de la page de garde (traces de recherche valorisées) est reprise dans la présentation du guidé.

## Limites de l'extraction du sujet

- **Page 2, exercice 1, partie B, Q1.** L'arbre de probabilité est une image absente de `sujet.txt`. Lu sur le PDF : premier niveau $D$ (poids $x$) et $\overline{D}$ (poids $1-x$), quatre branches du second niveau marquées « … » à compléter. Les valeurs $0{,}96$, $0{,}04$, $0{,}03$ et $0{,}97$ découlent du texte de l'énoncé ; rien n'est inventé.
- **Pages 2 et 3.** Les barres des événements contraires disparaissent à l'extraction ; elles sont restituées d'après le PDF.
- **Page 4, exercice 2.** L'exposant de $f(x)=2x\,\mathrm{e}^{-x}$ est aplati dans le texte (lu sur le PDF). Dans le script de la Q4.b, le signe moins de `ln(2) - u` est extrait comme un tiret demi-cadratin ; le corrigé l'écrit en ASCII.
- **Page 5, exercice 3, Q7.** Les bornes $0$ et $\dfrac{\pi}{2}$ de l'intégrale sont éclatées sur plusieurs lignes ; vérifiées sur le PDF. Le point isolé sous « Exercice 3 (5 points) » figure aussi dans le PDF : sans effet.
- **Page 6, exercice 4.** Les coordonnées du vecteur $\vec{n}\,(1\,;3\,;5)$ et les représentations paramétriques des deux droites sont éclatées sur plusieurs lignes ; vérifiées sur le PDF.

## Vérifications mathématiques

- **Exercice 1.** $0{,}96\times 0{,}03=0{,}0288$ et $f(1)=1$. $f(0{,}05)=\dfrac{32}{51}\approx 0{,}6275$. Seuil exact $\dfrac{9}{41}\approx 0{,}2195$, avec $f\left(\dfrac{9}{41}\right)=0{,}9$. On a $f(0{,}21)\approx 0{,}8948$ et $f(0{,}22)\approx 0{,}9003$, ce qui confirme l'arrondi $0{,}22$.
- **Exercice 2.** Points fixes $0$ et $\ln 2$ ; $f(1)=\dfrac{2}{\mathrm{e}}\approx 0{,}736<1$. Les termes $u_1$ à $u_5$ ont été calculés à la main avec dix chiffres, par deux décompositions indépendantes des exponentielles. La suite a été prolongée par la relation exacte sur l'erreur $e_n=\ln 2-u_n$, à savoir $e_{n+1}=\ln 2-(\ln 2-e_n)\,\mathrm{e}^{e_n}$, qui découle de $f(\ln 2-e)=(\ln 2-e)\,\mathrm{e}^{e}$. On obtient $e_{10}\approx 1{,}508\times 10^{-4}$ et $e_{11}\approx 4{,}63\times 10^{-5}$, d'où $n=11$ ; les marges dépassent de loin les erreurs d'arrondi. Les conditions `>` et `>=` donnent le même rang. Aucun programme n'a été exécuté dans cette session : un contrôle à la calculatrice reste possible.
- **Exercice 3.** $h'(x)=\cos x-2\sin x=h(x)-\cos x-3\sin x$ ; $C=-2$. L'intégrale $5-2\,\mathrm{e}^{\frac{\pi}{2}}\approx -4{,}6210$ est retrouvée par deux primitives (calcul direct, puis à l'aide de l'équation $(E)$).
- **Exercice 4.** $\vec{n}\cdot\overrightarrow{AB}=\vec{n}\cdot\overrightarrow{AC}=0$ ; $B$ et $C$ vérifient l'équation ; $D$ donne $7$. Le point $K\left(\frac{1}{7}\,;\frac{3}{7}\,;\frac{26}{7}\right)$ vérifie les deux représentations ($t=\frac{1}{7}$, $s=-\frac{2}{7}$). $H\left(-\frac{1}{5}\,;-\frac{3}{5}\,;2\right)$ vérifie l'équation du plan. $DH=\dfrac{\sqrt{35}}{5}\approx 1{,}1832$, égal à $\dfrac{7}{\sqrt{35}}$ (contrôle par la formule de distance d'un point à un plan, hors programme et non utilisée dans les corrigés). Le fait admis sur $\mathcal{D}_2$ a été contrôlé : $\vec{u}_2$ est orthogonal à $\overrightarrow{AB}$ et à $\overrightarrow{AD}$, et $C\in\mathcal{D}_2$. Les arêtes $[AB]$ et $[CD]$ sont orthogonales, ce qui explique que les deux hauteurs se coupent.

## Choix de rédaction

- **Exercice 2, Q4.b.** Une ligne `from math import exp, log as ln` est ajoutée pour rendre le script exécutable, et signalée comme telle ; le reste du script est celui du sujet.
- **Exercice 4, Q3.b.** Le point d'intersection, non nommé par le sujet, est appelé $K$.
- **Exercice 1, Q5.a.** La valeur exacte $\dfrac{9}{41}$ est donnée avant l'arrondi demandé.
- **Exercice 3, Q2.** Le résultat du cours est cité, puis redémontré brièvement.

## Vérifications de forme

- 32 questions et sous-questions (exercice 1 : 8 ; exercice 2 : 9 ; exercice 3 : 7 ; exercice 4 : 8). Chaque corrigé compte 32 titres `### Q…` et 32 `#### Solution`, dans l'ordre du sujet.
- Guidé : 50 indications, au moins une avant chaque solution ; 35 encadrés méthode ou piège ; aucun encadré jury ; rappels de cours en tête de chaque partie.
- Longueur : 19 910 caractères pour le brut, 43 028 pour le guidé (rapport 2,16).
- Délimiteurs `$$` appariés (82 dans le brut, 92 dans le guidé). Ni `align`, ni `\newcommand`, ni TikZ ; vecteurs en `pmatrix`. Une seule relation par ligne de bloc et au plus six formules en ligne par ligne de texte, contrôlées par recherche de motifs. Aucun caractère de contrôle ni tabulation.
- Non vérifié : le rendu KaTeX et le script `verifier_corriges.py` (pas de méta dans ce lot). Seules des commandes de lecture (`ls`, `wc`) ont été lancées ; aucun programme de calcul ni de rendu n'a été exécuté.
