# Revue — Mines-Ponts MP — Informatique 2020

L'énoncé extrait est la seule source fournie ; aucune copie antérieure ni aucun rapport de jury ne sont disponibles. Les 33 questions sont traitées dans les deux versions. Aucune réponse ne dépend d'une figure manquante. Les symboles détériorés à l'extraction sont remplacés par des notations définies dans le corrigé, notamment $\Sigma$, $\lambda$ et $D_{u,v}$.

## Points de fond

- **Q11 — Hypothèse probabiliste insuffisante au sens littéral.** Un support uniforme n'impose pas une attribution indépendante du motif des répétitions. Le corrigé démontre la borne pour le renommage uniforme sans remise d'un motif fixé et distingue ce modèle des résidus indépendants de Q10. Le guidé montre pourquoi une attribution des répétitions après observation des collisions peut invalider la borne.
- **Q30 — Assertion fausse pour les sous-intervalles arbitraires.** Trois clés de poids $1,1,x$ donnent un intervalle d'affinité de l'optimum entier traversant un changement de racine du suffixe à deux clés. Le contre-exemple remplace la démonstration impossible. La constance de l'arbre canonique entier et le raffinement fini pour les suffixes suffisent ensuite. Q32 ne compare pas des racines à deux poids différents par une application directe de $E(n)$ ; Q33 traite les poids nuls et les ex æquo.

## Conventions et points de forme

- **Q4 — Espace en fonction de $\lambda$ seul.** La demande doit être assortie d'une convention sur la pile. Le corrigé distingue les structures de données, en $\Theta(\lambda)$, de l'espace incluant les appels non terminaux du code fourni, en $\Theta(\lambda+n)$.
- **Q16 — Nom de fonction.** Le libellé décrit un appel à `tableau_creux` alors que l'identificateur demandé est `est_present`. C'est ce dernier qui est défini.
- **Q6, Q13, Q21 — Ordres de grandeur.** Aucun texte de courriel précis ni format de mot machine ne sont imposés. Le choix de 256 cases est une suggestion et les volumes en Mio sont conditionnels à la taille d'une case.
- **Q26 à Q33 — Indices.** Une racine sur $[u,v]$ est prise entre $u$ et $v$ inclus, y compris pour le dernier singleton de l'alphabet. Le départage par le plus grand indice est conservé du remplissage des tables jusqu'à la preuve.

## Compteurs

Les compteurs portent sur les points de la source ayant demandé une rectification de fond (Q11, Q30) ou une précision de libellé (Q4, Q16). Une assertion réfutée par contre-exemple est comptée comme traitée.

erreurs_majeures: 2  
erreurs_mineures: 2  
questions_non_traitees_source: 0
