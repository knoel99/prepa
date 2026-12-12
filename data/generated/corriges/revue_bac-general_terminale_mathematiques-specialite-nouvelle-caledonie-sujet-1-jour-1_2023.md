# Bac général Terminale — Mathématiques (spécialité) — Nouvelle-Calédonie sujet 1, jour 1 2023 · Revue du corrigé

## Périmètre

Corrigé original : aucune copie IA source n'existait pour cette épreuve. La revue porte sur la relecture des deux versions rédigées, brut et guidé, contre les cinq pages du sujet 23MATJ1NC1. Les quatre exercices et toutes leurs sous-questions sont traités dans l'ordre du sujet, sous les repères Q1 à Q35 ; le numéro d'origine (partie, question, lettre) figure sous chaque repère. Aucun rapport de jury n'existe pour cette épreuve : les deux encadrés `[!JURY]` du guidé énoncent des exigences générales de rédaction, sans citation ni attribution.

## Vérifications mathématiques

- **Exercice 1.** $P(V\cap\overline{L})=0{,}48$ et $P(V\cap L)=0{,}12$, d'où $P(\overline{V}\cap L)=0{,}30$ par différence. Ensuite $P_{\overline{V}}(L)=0{,}75$, et $P_L(V)=\frac{2}{7}\approx 0{,}2857$, arrondi à 0,29. Partie B : $0{,}42\times 0{,}005=0{,}0021$ et $0{,}58\times 0{,}12=0{,}0696$, donc $P(A)=0{,}0717$ et 71,7 avaries en moyenne sur 1000 locations. Partie C : la loi est $\mathcal{B}(40\,;0{,}42)$. La probabilité $P(X\leq 14)$ a été recalculée à la main par la relation $\frac{P(X=k+1)}{P(X=k)}=\frac{40-k}{k+1}\times\frac{21}{29}$, à partir de $0{,}58^{40}\approx 3{,}444\times 10^{-10}$. Le terme $P(X=14)\approx 0{,}087\,144$ a été recoupé par un calcul direct en logarithmes. La somme vaut environ 0,232 064, d'où $P(X\geq 15)\approx 0{,}767\,94$, arrondi à 0,768, valeur cohérente avec l'approximation normale.
- **Exercice 2.** Les termes $u_1=12$, $u_2=53$ et $u_3=254$ sont retrouvés par la récurrence. La forme explicite $2\times 5^n+n+1$ redonne les mêmes valeurs. La suite auxiliaire a pour raison 5 et premier terme 2. La différence $u_{n+1}-u_n$ vaut $8\times 5^n+1$. Seuil : $u_9=3\,906\,260$ reste sous $10^7$, alors que $u_{10}=19\,531\,261$ le dépasse ; la fonction renvoie 10. Dans le programme, la mise à jour de `u` utilise `n` avant son incrémentation, conformément au squelette fourni.
- **Exercice 3.** Réponses vérifiées : **a, a, b, c, d**. Les dérivées des quatre propositions de la question 1 ont été calculées. Pour les droites, le système donne $r=-\frac{3}{2}$ et $s=\frac{1}{2}$ ; le point $\left(\frac{1}{2}\,;-\frac{1}{2}\,;\frac{3}{2}\right)$ vérifie les deux représentations. La substitution de $(\Delta)$ dans l'équation de $(P)$ donne $0=0$ pour tout paramètre. Les vecteurs normaux des deux plans ont un produit scalaire égal à 1 et ne sont pas colinéaires. Enfin $\cos\alpha=\frac{1}{3}$, soit environ 70,53°.
- **Exercice 4.** Les dérivées $f'(x)=8x+2-4x\ln(x)$ et $f''(x)=4(1-\ln(x))$ ont été recalculées, ainsi que $f'(e)=4e+2\approx 12{,}87$. Les valeurs de $f'$ en 7 ; 8 ; 7,8 ; 7,9 ; 7,87 ; 7,88 ; 7,873 et 7,874 ont été calculées à la main, avec $\ln 8\approx 2{,}079\,442$ et des développements limités du logarithme au voisinage de 8. Les signes sont stables : $f'(7{,}87)\approx 0{,}0149$ et $f'(7{,}88)\approx -0{,}0276$. Au millième, $f'(7{,}873)\approx 2{,}17\times 10^{-3}$ et $f'(7{,}874)\approx -2{,}08\times 10^{-3}$. On en tire $\alpha\approx 7{,}8735$ et $f(\alpha)=\alpha^2+\alpha\approx 69{,}866$, ce que recoupe le calcul direct $f(7{,}87)\approx 69{,}866$ (minorant du maximum).

## Limites de l'extraction texte et points de l'énoncé

- **Extraction texte.** `sujet.txt` a perdu presque tous les symboles mathématiques : noms d'événements, relation de récurrence, représentations paramétriques, expression de $f$, exposants des puissances de 10 et indices des droites et des plans. Le PDF local de cinq pages a été lu en entier pour les rétablir. Le sujet ne comporte aucune figure ; les arbres de l'exercice 1 sont construits par le corrigé, en blocs texte.
- **QCM, question 3.** Dans le PDF, la quatrième proposition (« orthogonale au plan (P) ») porte par erreur la lettre c, déjà employée. La bonne réponse est b ; les deux versions le signalent sans réattribuer de lettre.
- **Exercice 4, question 5.b.** L'encadrement $7{,}87<\alpha<7{,}88$ obtenu en 4.a donne seulement $69{,}80<f(\alpha)<69{,}98$, d'amplitude voisine de 0,17. Le corrigé affine l'encadrement de $\alpha$ au millième, puis en déduit $69{,}857<f(\alpha)<69{,}874$, et l'encadrement demandé $69{,}8<f(\alpha)<69{,}9$. Les deux versions l'expliquent.
- **Exercice 1, partie B, question 2.** Le nombre d'avaries est modélisé comme une somme de 1000 variables indicatrices : la linéarité de l'espérance suffit, sans hypothèse d'indépendance. La réponse « environ 72 » arrondit la moyenne 71,7.
- **Exercice 4, question 3.b.** L'intervalle retenu est $]0\,;e]$, fermé en $e$. En effet, la dérivée est croissante sur tout cet intervalle, la dérivée seconde ne s'annulant qu'en son extrémité.

## Erreurs et corrections pendant la relecture

| Question | Nature | Gravité | Correction |
| --- | --- | --- | --- |
| Q35 | encadrement de 4.a insuffisant pour l'amplitude demandée | majeure si non traitée | encadrement de $\alpha$ affiné au millième, amplitude finale $10^{-1}$ |
| Q23 | lettre c en double dans le sujet | mineure | signalée, réponse b inchangée |
| Q23 et Q33 (brut), rappels et Q35 (guidé) | phrases de plus de trois formules en ligne | forme | phrases scindées |

## Contrôle de forme

En-tête, avertissement et signature conformes dans les deux versions ; sections `## Présentation du sujet` et `## Bilan` présentes dans les deux. Chaque repère `### Q1` à `### Q35` est suivi d'un `#### Solution`, précédé dans le guidé d'une à trois indications. Aucun encadré pédagogique dans le brut. Ni environnement align nu, ni définition de macro, ni TikZ ; blocs de formules appariés, une relation par ligne de bloc.

Les calculs numériques ont été faits à la main : l'exécution locale d'un script de contrôle a été refusée dans cette session. Chaque valeur sensible (probabilité binomiale cumulée, signes de $f'$ autour de $\alpha$) a été recoupée par deux calculs indépendants.
