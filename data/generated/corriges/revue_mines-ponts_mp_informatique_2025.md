# Revue — Mines-Ponts MP — Informatique 2025

**Périmètre.** Les 28 questions ont été traitées dans les deux versions, à partir du texte extrait fourni. Aucune copie source distincte ni aucun rapport de jury n’a été fourni. Les compteurs d’erreurs ci-dessous recensent les anomalies du **texte fourni** qui nécessitent une correction ou une réserve, et non des erreurs laissées sans réponse dans le corrigé.

## Figures et données récupérables

- **Q5–Q7.** Les pointes de flèches et le marquage des états ne sont pas restitués dans l’extraction. Les dictionnaires de Q4 donnent les deux transitions et l’indicatrice de l’état final $a$. La lecture retenue pour l’exemple est l’état initial $\varepsilon$, d’où la parité impaire. La flèche initiale n’est pas vérifiable graphiquement dans le texte seul : si l’on changeait seulement cet état initial en $a$, le langage serait celui de la parité paire. La réponse négative à Q6 ne dépend pas de cette limite.
- **Q14–Q16.** L’ordre des étiquettes de la figure 1 et les descriptions de chemins permettent d’identifier la feuille la plus à droite, $b$. Aucun tracé supplémentaire n’est nécessaire.
- **Q22 et Q26.** La définition des transitions et la règle « appartenance vraie à gauche » suffisent. Aucune réponse ne repose sur une flèche inventée. Il n’y a pas de question laissée de côté faute de figure.

## Anomalies mineures

1. **Exemple avant Q15 : appartenances inversées.** Pour $L$ dénoté par $ab^*a$, le mot $abb$ est refusé, tandis que le mot obtenu en lui ajoutant $bbbba$ est accepté. Avec ces réponses, la feuille $a$ annoncée est cohérente.
2. **Notations avant Q24 : écriture du suffixe.** La suite d’indices imprimée pour $\sigma_i$ n’est pas celle d’un suffixe. La longueur et la factorisation données fixent sans ambiguïté $\sigma_i=c_{i+1}\cdots c_{\gamma-1}$ pour $i<\gamma$.
3. **Q24 : indice terminal.** Il n’existe ni lettre $c_\gamma$ ni suffixe de longueur $-1$. Le reste à lire après $\pi_\gamma$ est vide ; cela donne $\tau_\gamma=p_\gamma$ et $\widehat\tau_\gamma=\widehat p_\gamma$. L’état noté $q_\varepsilon$ est lu comme l’état initial $\varepsilon$.

## Anomalies majeures

1. **Admission avant Q25 : le suffixe restant n’est pas nécessairement un discriminant.** L’inégalité de Q24 assure une divergence, pas la séparation demandée. Le crible à deux feuilles pour $L=\{aa,aaa\}$ et le contre-exemple $aaa$ montrent qu’aucun indice ne remplit nécessairement les trois conditions. La fonction `split` traite la recherche conditionnelle demandée ; l’absence possible de résultat est explicitée.
2. **Admission avant Q26 : la feuille modifiée n’est pas celle où arrive le nouveau mot.** À un indice de divergence de Q25, le criblat de $p_jc_j$ est $\widehat p_{j+1}$, distinct de la feuille $p_{j+1}$ à remplacer. Même un suffixe effectivement séparateur ne résout pas ce défaut. La substitution demandée est donnée en Q26. Pour que Q27–Q28 valent sans admission contradictoire, `split_valide` utilise deux mots de même ancien criblat et un suffixe qui les sépare ; la conservation du crible et la croissance d’une feuille sont démontrées.

## Compteurs

erreurs_majeures: 2

erreurs_mineures: 3

questions_non_traitees_source: 0
