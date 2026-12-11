# ENS Groupes C/S, M et I — Informatique 1997 · Revue

## Périmètre et verdict

Les deux corrigés couvrent les 25 questions des trois parties. La rédaction originale et la relecture s'appuient sur les dix pages de `sujet.txt` et sur le PDF local de la même épreuve pour contrôler les figures et les passages mal extraits. Le dossier de l'annale contient ces deux pièces. Aucune copie antérieure de ce sujet n'a été trouvée dans le dossier des copies générées.

## Figures et extraction du texte

| Question | Constat | Traitement |
| --- | --- | --- |
| Q1 | Dans le texte extrait, les figures 1, 4 et 5 sont réduites à leurs légendes et à quelques marques isolées. Les seules données textuelles de taille, de hauteur et d'épaisseur ne suffisent pas à fixer la matrice. | La figure 5 du PDF local porte les épaisseurs de l'arbre de la figure 1. Le dépouillement donne les effectifs 3, 4, 1 et 1 pour les biépaisseurs $(1,1)$, $(1,2)$, $(2,2)$ et $(2,3)$. Les corrigés donnent le comptage et les dénominateurs 7 et 2, avec le tronc. |
| Q10 | L'extraction déforme le dernier crochet de l'intervalle de bonne répartition. | Le PDF donne $]0,1[$. La conversion en indice couvre aussi les bornes dans la formulation « compris entre 0 et 1 ». |
| Q18 | Les dessins de la figure 10 manquent dans le texte extrait et le crochet après `klm` y est mal reconnu. | Le PDF montre les deux dessins correspondants et le mot étiqueté `ab[cd]ef[g[h]i]j[klm]no`. La substitution lettre par lettre donne `aa[aa]aa[a[a]a]a[aaa]aa`. |
| Q20 et Q22 | Des caractères des ensembles et des facteurs sont altérés. Le texte affiche également « Question 32 » entre les questions 21 et 23. | La page 10 du PDF confirme les facteurs $x_j$ dans $\Sigma^*$ en Q20 et le numéro 22 pour la question sur les formes parfaites. |

## Points de fond et conventions

- **Q6–Q7, dénombrement.** Le dénombrement principal distingue les enfants gauche et droit. Les deux textes donnent aussi le nombre obtenu en identifiant leurs échanges. La taille minimale pour une épaisseur donnée est démontrée séparément, avec le cas de la feuille.
- **Q11–Q12, terminaison et fréquences.** La seule somme de ligne égale à 1 autorise formellement des coefficients négatifs, incompatibles avec les fréquences de Q12. La réponse suppose donc des coefficients positifs ou nuls pour cette interprétation. Q11 fournit un contre-exemple à l'arrêt garanti et Q12 énonce l'arrêt presque sûr sous des hypothèses explicites. La proximité empirique avec la matrice cible porte sur des tirages regroupés par épaisseur. La taille aléatoire d'une réalisation isolée peut affecter cette lecture, notamment sur la ligne du tronc.
- **Q13–Q17, modèle de registres.** Les soustractions et le quotient conservent l'ordre des opérandes. Le minimum admis à Q15 concerne l'évaluation récursive sans sauvegarde des intermédiaires en mémoire. Avec des cases temporaires et des transferts supplémentaires, deux registres suffisent. L'égalité prouvée en Q17 concerne le nombre de registres de la stratégie demandée.
- **Q22–Q24, structure de branchement.** Pour Q22 et Q23, l'interprétation principale contracte les sommets à un seul fils, conformément à la formulation sur la seule structure de branchement. La variante qui conserve ces sommets est donnée dans les deux textes. Pour Q23, le fils gauche désigne la branche latérale mise entre crochets et le fils droit la continuation axiale. Cette convention donne le peigne orienté de Q4 et permet l'automate fini demandé. La figure 10 montre qu'une branche codée comme latérale peut partir de l'autre côté dans le dessin.
- **Q25, primitives de dessin.** Le déplacement après chaque appel à `tracer` est explicite. L'algorithme fonctionne que cette primitive mette elle-même ou non à jour le point courant.

## Vérifications effectuées

- Lecture séparée des trois parties et contre-vérification des deux corrigés.
- Énumération des arbres binaires stricts ordonnés de taille 0 à 8 pour contrôler Q6 et Q7.
- Exécution des trois programmes-machines de Q13 à Q15 sur des valeurs rationnelles, avec contrôle de l'ordre des chargements et du nombre de registres employés.
- Comparaison exhaustive, pour les mots de longueur 0 à 10 sur `a[]`, de la grammaire et du test de Q24, du test de perfection de Q22 et des reconnaissances de peignes de Q23.
- Contrôle des titres, de la numérotation, des indications, de la taille du guidé, des délimiteurs mathématiques et des caractères de contrôle.
