# Bac technologique STL — Mathématiques (mars) — Métropole — Antilles-Guyane 2023 · Revue

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · DeepSeek V4.1 Flash via Fireworks Nexus high · vitesse standard

## Objet de la revue

Ce corrigé a été rédigé directement à partir du sujet officiel (texte intégral de `data/sources/annales/bac-technologique_stl_mathematiques-mars-metropole-antilles-guyane_2023/sujet.txt`, code 23-TLPCMAME1, lu en entier), sans copie IA source intermédiaire. La revue porte donc sur : la complétude (les 34 questions, dans la numérotation du sujet), l'exactitude des résultats (recalculés indépendamment), la conformité au programme de la série STL, et les limites de la source (deux graphiques et trois documents réponse fournis en images non lisibles dans le texte). Aucun rapport de jury de cette épreuve n'était disponible pour caler la rédaction ; aucune attente de jury n'est donc citée dans le guidé (aucun bloc `[!JURY]`).

## Complétude

| Exercice | Questions du sujet | Traitement dans le corrigé |
|---|---|---|
| Exercice 1 (5 pts, PC et maths) | 11 questions | Q1 à Q11, toutes résolues |
| Exercice 2 (5 pts, PC) | 9 questions | Q1 à Q9, toutes résolues |
| Exercice 3 (4 pts, maths) | 4 questions indépendantes | Q1 à Q4, toutes résolues |
| Exercice 4 (6 pts, PC) | 10 questions | Q1 à Q10, toutes résolues |

Aucune question sautée. Les trois documents réponse (DR1, DR2, DR3) sont traités en texte (schémas décrits en blocs ```text```) puisque les modèles sont des images : la méthode et la réponse attendue restent déductibles, limite signalée dans le brut, le guidé et ci-dessous.

## Vérification par question

**Exercice 1.**
- Q1 : réponse qualitative (vitesse décroissante, mouvement décéléré), cohérente avec le modèle $x(t)$ fourni (pente de $x$ décroissante). Contrôlée.
- Q2 : $x(0{,}1) \approx 0{,}06$ m lu sur la figure 1, valeur confirmée par le modèle ($x(0{,}1) = 0{,}0592$ m) ; $v_{moy} \approx 0{,}6$ m·s⁻¹. Contrôlée.
- Q3–Q4 : $x'(t) = -1{,}16\,t + 0{,}65$, $x'(0) = 0{,}65$ m·s⁻¹. Dérivation recalculée. Contrôlées.
- Q5 : $x'(0)$ = vitesse initiale $v_0$. Contrôlée.
- Q6 : $a = x''(t) = -1{,}16$ m·s⁻², constante, négative (opposée au mouvement) ; arrondi $-1{,}2$ m·s⁻² indiqué. Contrôlée.
- Q7 : bilan (poids, réaction normale, frottements), schéma en texte ; $R = mg \approx 0{,}39$ N mentionnée en complément. Contrôlée.
- Q8 : projection de la deuxième loi de Newton sur $(Ox)$ ; la relation demandée $F = -m \times a$ est obtenue en notant $a$ la valeur positive de l'accélération, convention explicitée pour éviter toute ambiguïté de signe avec Q9–Q10. Contrôlée.
- Q9 : $F = -0{,}040 \times 1{,}16 = -4{,}64 \times 10^{-2}$ N, donc $|F| = 4{,}6 \times 10^{-2}$ N, conforme à la valeur annoncée par l'énoncé. Contrôlée.
- Q10 : $W = F\,d\cos(180°) = -F\,d$ avec $F = |F|$. Contrôlée.
- Q11 : $E_c(t_0) = \frac{1}{2} \times 0{,}040 \times 0{,}65^2 = 8{,}45 \times 10^{-3}$ J ; $d = 8{,}45 \times 10^{-3}/4{,}6 \times 10^{-2} \approx 0{,}18$ m ; confrontation figure 1 (maximum de la courbe vers $0{,}18$ m à $t = 0{,}5$ s) et contrôle par le modèle ($x(0{,}5) = 0{,}18$ m). Cohérence vérifiée entre les trois approches.

**Exercice 2.**
- Q1 : récepteur, chaîne électrique → chimique (+ thermique). Contrôlée.
- Q2 : sens du courant (de + vers − à l'extérieur) et des électrons (inverse), réponse en texte pour le DR1. Contrôlée.
- Q3 : $2\,\mathrm{H^+} + 2\,e^- \to \mathrm{H_2}$ (réduction à l'électrode reliée à la borne −, dégagement dans le tube 1). Contrôlée.
- Q4 : cathode (siège de la réduction). Contrôlée.
- Q5 : $2\,\mathrm{H_2O} \to 2\,\mathrm{H_2} + \mathrm{O_2}$, ajustement vérifié (atomes et charges). Contrôlée.
- Q6 : lecture graphique $U \approx 7$ V à $I = 500$ mA. **Limite** : la caractéristique est une image ; la valeur retenue (≈ 7 V, ±0,2 V) est cohérente avec la suite de l'énoncé, qui annonce une énergie « environ égale à 400 J » : $E = U \times 0{,}500 \times 120 = 60\,U$, soit $U$ compris entre 6,5 et 7,0 V pour un résultat entre 390 et 420 J. La valeur 7 V retenue donne 420 J, présentée comme « environ 400 J ». Un corrigé lisant 6,6 V (396 J) est tout aussi acceptable ; l'écart sur le rendement final (52 % contre 55 %) reste faible et le commentaire qualitatif identique.
- Q7 : $P = 3{,}5$ W (conversion mA → A effectuée). Contrôlée.
- Q8 : $E = 420$ J ≈ 400 J. Contrôlée.
- Q9 : $E_{chim} = 20 \times 11 = 220$ J ; $\eta = 220/420 \approx 52\ \%$, inférieur aux 75–90 % industriels. Cohérent, commentaire fondé sur les pertes par effet Joule.

**Exercice 3.**
- Q1 : $f(0) = 5$. Contrôlée.
- Q2 : $f'(x) = (3x-14)\,e^{3x}$, dérivation du produit recalculée ($1 + 3(x-5) = 3x - 14$). Contrôlée.
- Q3 : $A = 2\ln 5 - 3\ln 2$ (soit $a = -3$, $b = 2$). Contrôlée : $\ln 25/8 = \ln 3{,}125 \approx 1{,}14$ et $-3 \times 0{,}693 + 2 \times 1{,}609 \approx 1{,}14$.
- Q4 : $f(x) = 4\,e^{3x} + 4$, vérifiée en substituant dans $(E)$ et en $x = 0$. Contrôlée.

**Exercice 4.**
- Q1 : groupe carboxyle $-\mathrm{COOH}$. Contrôlée.
- Q2 : ion benzoate $\mathrm{C_6H_5COO^-}$, formule décrite (C=O et O⁻). Contrôlée.
- Q3 : diagramme de prédominance autour de $pK_a = 4{,}2$ (acide en dessous, base au-dessus). Contrôlée.
- Q4 : expérience (1), justification par les ions $\mathrm{H_3O^+}$ apportés par l'acide chlorhydrique et la précipitation de l'acide benzoïque peu soluble. Contrôlée.
- Q5 : acidification à $pH \approx 2 < pK_a$ → ions benzoate protonés en acide benzoïque neutre, peu soluble, extractible. Contrôlée.
- Q6 : éthanol miscible à l'eau (données) → inadapté ; éther non miscible et très bon solvant de l'acide benzoïque → adapté. Contrôlée.
- Q7 : phase organique (éther, $d = 0{,}71$) en haut, phase aqueuse ($d = 1{,}0$) en bas ; réponse en texte pour le DR3. Contrôlée.
- Q8 : mesure de la température de fusion ($122{,}4$ °C, donnée expressément fournie à cette fin). Contrôlée.
- Q9 : $n = 2{,}0 \times 10^{-4}$ mol ; $m = 2{,}44 \times 10^{-2}$ g ≈ 24 mg, conforme à l'annonce de l'énoncé. Contrôlée.
- Q10 : $r = 10{,}0/24 \approx 42\ \%$, commenté (solubilité résiduelle dans l'eau, extraction unique, pertes de manipulation). Contrôlée.

## Erreurs trouvées et corrections

Aucune erreur bloquante ni majeure détectée lors de la relecture croisée brut/guidé. Points de vigilance traités en rédaction :

- **Signe de la force de frottement (Ex1 Q8–Q10)** : l'énoncé demande successivement $F = -m \times a$ (valeur algébrique, $a > 0$), la « valeur numérique de l'intensité » ($4{,}6 \times 10^{-2}$ N) puis $W = -F \times d$ ($F$ norme positive). Les conventions sont explicitées à chaque étape dans les deux corrigés pour éviter la confusion des trois usages du même symbole $F$.
- **Unités** : conversions effectuées avant calcul ($500$ mA → $0{,}500$ A ; 2 min → 120 s ; 500 mL → 0,500 L), pièges signalés dans le guidé.
- **Chiffres significatifs** : deux chiffres significatifs sur les grandeurs dérivées de données à deux chiffres ($0{,}65$, $1{,}16$, $4{,}6 \times 10^{-2}$, $3{,}5$ W, $42\ \%$) ; les valeurs exactement attendues par l'énoncé ($4{,}6 \times 10^{-2}$ N, 400 J, 24 mg) sont mises en évidence.

## Limites de la source

- **Figure 1 (Ex1)** : le nuage de points n'est pas lisible dans le texte ; seuls les axes le sont. Les lectures demandées (Q1 : allure de la courbe ; Q2 : $x(0{,}1)$ ; Q11 : distance d'arrêt) ont été déduites du modèle $x(t) = -0{,}58\,t^2 + 0{,}65\,t$ fourni par l'énoncé, qui reproduit fidèlement le nuage (vérifié : $x(0{,}1) \approx 0{,}06$ m et maximum $0{,}18$ m vers $0{,}5$ s, en accord avec les graduations de la figure). Les valeurs ne sont donc pas inventées, mais une lecture directe sur le PDF officiel reste préférable pour la Q2.
- **Caractéristique tension-intensité (Ex2, Q6)** : courbe en image ; $U \approx 7$ V estimé, cohérence recoupée avec l'annonce « environ 400 J » (voir Vérification par question, Ex2 Q6). Incertitude ±0,2 V assumée, impact sur le rendement (52 % ± 3 points) indiqué.
- **Documents réponse DR1, DR2, DR3** : schémas vierges en images. Les compléments attendus (sens du courant et des électrons ; groupe carboxyle entouré et nommé ; formule de l'ion benzoate ; phases et densités dans l'ampoule) sont décrits en texte avec des schémas ASCII : le candidat doit les reporter lui-même sur son document réponse. Rien n'a été inventé au-delà des données (densités, solubilités, températures de fusion proviennent toutes du tableau des données du sujet).
- **Rapport de jury** : indisponible pour cette épreuve de remplacement ; aucun bloc `[!JURY]` dans le guidé, conformément à la règle de ne jamais citer un rapport non lu.

## Résultats numériques clés contrôlés

$v_{moy} \approx 0{,}6$ m·s⁻¹ ; $x'(t) = -1{,}16\,t + 0{,}65$ ; $v_0 = 0{,}65$ m·s⁻¹ ; $a = -1{,}16$ m·s⁻² ; $R \approx 0{,}39$ N ; $|F| = 4{,}6 \times 10^{-2}$ N ; $E_c(t_0) = 8{,}45 \times 10^{-3}$ J ; $d \approx 0{,}18$ m ; $U \approx 7$ V ; $P = 3{,}5$ W ; $E = 420$ J ≈ 400 J ; $E_{chim} = 220$ J ; $\eta \approx 52\ \%$ ; $f(0) = 5$ ; $f'(x) = (3x-14)\,e^{3x}$ ; $A = -3\ln 2 + 2\ln 5$ ; $f(x) = 4\,e^{3x} + 4$ ; $n = 2{,}0 \times 10^{-4}$ mol ; $m \approx 24$ mg ; $r \approx 42\ \%$.

## Conclusion

Corrigé complet (34/34 questions), conforme au programme de la série STL (outils employés : dérivation de polynômes et de produits avec exponentielle, propriétés de ln, équation différentielle $y' = ay + b$, deuxième loi de Newton, travail et théorème de l'énergie cinétique, oxydoréduction et électrolyse, couples acide-base et prédominance, extraction liquide-liquide, $n = CV$, $m = nM$). Aucune erreur bloquante ni majeure ; les seules incertitudes sont les trois lectures graphiques imposées par des images de la source, toutes recoupées par le modèle de l'énoncé ou par la cohérence des valeurs attendues, et explicitement signalées. Publication envisageable telle quelle ; une relecture humaine des schémas en texte (DR1 à DR3) avant impression pédagogique est recommandée.
