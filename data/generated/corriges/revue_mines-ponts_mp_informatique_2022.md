# Revue — Mines-Ponts MP — Informatique 2022

Rédaction originale à partir de l'extrait de l'énoncé (`data/sources/annales/mines-ponts_mp_informatique_2022/sujet.txt`, 9 pages, problème unique de 27 questions en OCaml). Aucune copie antérieure ni aucun rapport de jury ne sont fournis. Les deux corrigés comportent les questions Q1 à Q27, dans la numérotation du sujet.

## Limites de la source

- **Figure 1 (Q11)** : l'extraction texte ne conserve pas la géométrie de l'arbre (les alignements de colonnes des étiquettes sont perdus), de sorte que la liste nominative des 9 mots du trie n'est pas récupérable avec certitude depuis le texte seul. Q11 donne la méthode de lecture (chemins de la racine jusqu'à une arête `$`) et les données chiffrées de la légende (9 mots, 28 arêtes) ; aucun mot n'est inventé. La liste exacte figure sur la figure originale du PDF.
- **Q20** : il est demandé un dessin d'automate ; il est fourni en bloc texte (liste des transitions + schéma), constructible sans aucune figure.
- **Exemple de script de la section 3 (correct$ → incorekte$)** : lisible en texte, il illustre les définitions sans être nécessaire aux réponses.

## Vérifications

- **Q1** : la signature `int list -> int` est justifiée par la branche `[] -> max_int` (type `int` de `max_int`) ; cohérent avec `[a] -> a`.
- **Q2, Q3** : la longueur de la liste diminue d'exactement 1 par appel récursif (terminaison, $n-1$ appels récursifs) ; la récurrence prouve que `mystere` renvoie le minimum de la liste non vide (`max_int` sinon, neutre de `min`).
- **Q4** : appel récursif terminal (pile constante) ; mémoire vivante = entrée + liste courante, $O(n)$, optimal car l'entrée seule occupe $O(n)$.
- **Q5, Q6** : bords $d_{i,0}=i$, $d_{0,j}=j$ ; récurrence de Levenshtein à trois termes (identité/substitution, suppression, insertion), cohérente avec les bords.
- **Q7–Q9** : code OCaml conforme aux indications du sujet (`Array.make`, `Array.make_matrix`, indices depuis 0) ; complexité $O(mn)$ puis $O(|\ell_c|\,m\,n_{max})$.
- **Q10** : décomposition en blocs entre symboles identiques appariés ; coût minimal d'un bloc de longueur $p$ vers un bloc de longueur $q$ = $\max(p,q)$ ; d'où $k=\sum_i \max(|b_i|,|c_i|)$.
- **Q13–Q18** : définitions de `trie_vide`, `trie_motvide`, `trie_singleton`, `trie_mem`, `trie_add`, `trie_trim` conformes au type `trie = Node of trie char_map` et aux fonctions `CharMap` de l'énoncé ; Q17 : persistance ⇒ un seul exemplaire de `trie_vide`, partagé.
- **Q19** : comptage par scripts d'au plus $k$ opérations (position ≤ $m+k$, symbole parmi 28) ⇒ $O(m^k)$ mots ; `trie_mem` en $O(m+k)$ ; total $O(m^{k+1})$.
- **Q20** : automate à 4 états, transition depuis l'état « ccm » sur 'p' indéfinie ; l'état courant est la longueur du plus long préfixe de `ccmp` suffixe du mot lu — accepte exactement les mots sans le facteur `ccmp`.
- **Q21, Q22** : filtrage d'arêtes selon `delta q x`, complexité $O(|t|)$ (δ en temps constant, domaine des clés `char` borné).
- **Q23** : l'argument « supprimer le dernier symbole des deux mots » donne $\mathrm{dist}(b,c) \le \mathrm{dist}(b\$,c\$)$ ; l'autre sens par prolongement du script par identité sur `$` ; équivalence k-script ⇔ distance ≤ k.
- **Q24, Q25** : les complétions listées (suppr, subs, h-ins-puis-id selon les occurrences de $c_{j+1}$ dans le suffixe $s$, avec les conditions de coût) épuisent les cas des définitions (β vide, de longueur 1 distincte, ou de longueur $h+1$ se terminant par $c^0_j$) ; en Q25, seul `h-ins-puis-id` convient car β_{n+1} doit se terminer par `$`.
- **Q26, Q27** : états $(p,\kappa)$ avec $p$ préfixe de $b\$$ et coût $\kappa$ ; `delta` renvoie la liste des successeurs ; complexité $O(|t|m^2k)$, polynomiale, préférable à la déterminisation ($2^{O(mk)}$ états possibles).
- **Conventions OCaml** : `<=` sur `int`, `max_int`, `List.length`, `Array.make`, `Array.make_matrix`, `CharMap.empty/add/find/is_empty/filter_map` — conformes aux indications de l'énoncé ; code en blocs `ocaml`.

## Erreurs trouvées et corrections

Aucune erreur majeure relevée à la relecture. Points de vigilance consignés : (Q11) limite de la source (figure illisible dans le texte) ; (Q26) le coût de `h-ins-puis-id` est $|u|$, pas 1 — signalé en piège dans le guidé ; (Q8) les symboles $b_{i+1}$, $c_{j+1}$ sont `tb.(i)`, `tc.(j)` — signalé en piège dans le guidé.

## Compteurs

- erreurs_majeures: 0
- erreurs_mineures: 0
- questions_non_traitees_source: 1

Le dernier compteur concerne Q11 : la réponse nominative (liste des 9 mots) dépend de la figure 1, illisible dans l'extraction texte ; la méthode et les données de la légende sont données dans les deux corrigés. Aucune question numérotée n'est omise.
