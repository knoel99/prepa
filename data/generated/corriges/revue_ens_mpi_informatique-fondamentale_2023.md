# ENS MPI — Informatique fondamentale 2023 · Revue

## Source et périmètre

Le fichier demandé, `data/sources/annales/ens_mpi_informatique-fondamentale_2023/sujet.txt`, contient uniquement une fiche descriptive au format JSON. Elle indique qu'il s'agit de la composition commune MP et MPI des quatre ENS. Le nom du PDF source, `23_mp_sujet_InfoFond.pdf`, et sa provenance concordent avec l'entrée MP-MPI du registre local `src/bellecopie/corpus/banques_donnees/ens_informatique_2023.py`.

La lecture intégrale de la fiche a donc été complétée par celle de `data/sources/annales/ens_mp-mpi_informatique-fondamentale_2023/sujet.txt`, de la couverture à Q4.11. La couverture confirme les deux filières, la date du 21 avril 2023 et la durée de quatre heures. Le sujet « Concision et ambiguïté » compte 34 questions, réparties en 8, 9, 6 et 11 questions. Les deux versions suivent cette numérotation, y compris les sous-questions.

La revue porte sur les deux rédactions MPI. Aucune copie de candidat n'est évaluée. Les recherches et vérifications ont utilisé exclusivement les fichiers locaux, sans téléchargement.

## Limites de la transcription

- **Figure 1, Q1.1 à Q1.3 et Q2.1 — incidence majeure.** Le texte extrait conserve les étiquettes, mais il perd le sens des flèches et les doubles cercles. La figure est lisible à la page 3 du PDF commun local, page imprimée 2. Les trois automates partent de 1, acceptent en 2 et passent de 1 à 2 sur $b$. Seules les boucles changent. La table de Q1.2 transcrit les arcs vérifiés sur cette figure. La table de Q2.1 en est déduite. Aucune transition ne reste conjecturale.
- **Parties 3 et 4 — incidence majeure.** L'extraction place des exposants sur la ligne de base et déforme la matrice exemple. Les pages imprimées 6 à 9 du même PDF confirment les puissances de deux, les bornes et la distinction entre la suite $s^r$ et le mot $s_i$. Les entrées de $M_2$ ont été recalculées par le critère d'intersection.
- **Q3.5 et Q3.6 — précision de domaine.** La mention des entiers naturels est lue sous l'hypothèse $n\ge 1$ posée au début de la partie 3. Le langage $L_0$ n'y est pas défini. Les constructions de Q4.2 et Q4.3 couvrent en revanche l'alphabet vide.

## Points de fond relus

| Questions | Risque | Traitement retenu |
|---|---|---|
| Q1.3 à Q1.8 | Confondre bifurcation et ambiguïté | Le passage de 1 à 2 est libre, imposé au dernier $b$ ou imposé au premier $b$ selon l'automate. Le miroir donne une bijection sur les calculs acceptants. Les trois exemples de Q1.8 respectent la limite de quatre états. |
| Q2.1 à Q2.3 | Perdre une divergence passée ou supposer le mot accepté | Le bit reste à un après une rencontre. Q2.2(iv) utilise le langage non vide pour choisir un mot. Pour un mot imposé, il faut et il suffit que ce mot soit accepté pour qu'un tel calcul existe. |
| Q2.4 à Q2.6 | Oublier les couples diagonaux ou sous-estimer la construction | Les couples de transitions sont ordonnés et une même transition peut être prise deux fois. Le temps quadratique inclut les listes, les marquages et le parcours depuis tous les états initiaux. |
| Q2.7 à Q2.9 | Oublier le choix initial ou confondre seuil et égalité | Un mot de longueur $k$ donne $k+1$ positions d'états. Les compteurs sont plafonnés à $k$ pour le seuil et à $k+1$ pour l'égalité. |
| Q3.1 à Q3.6 | Décaler d'une lettre le test depuis la fin | Les mots courts sont rejetés. Avec un rang $r$ compté depuis 1 à gauche, le suffixe est de longueur $r-1$. La minoration vaut pour tout automate déterministe complet du langage. |
| Q4.1 à Q4.4 | Supposer que le préfixe fixe l'état dans un automate non ambigu | Le recollement produit les deux mots croisés. L'unicité du calcul acceptant justifie ensuite l'identification des coupures. |
| Q4.5 à Q4.8 | Compter un état plusieurs fois ou prouver une seule inclusion | La somme porte sur des états distincts. Le croisement et l'unicité justifient chaque coefficient. Les différences de colonnes engendrent les vecteurs de base des parties non vides, d'où l'égalité des espaces et le rang, sans raisonnement circulaire. Le guidé fournit aussi une preuve par blocs. |
| Q4.9 à Q4.11 | Ajouter deux états sans prouver qu'ils sont distincts et nouveaux | Les deux facteurs sans répétition excluent les états initiaux et finaux du premier décompte. L'acceptation d'un mot impose leur existence et le rejet du mot vide les sépare. |

## Contrôles effectués

Les essais suivants ont été menés en mémoire. Ils complètent les démonstrations.

- Les tables de Q1.2, Q2.1 et Q3.1 ont été relues dans le brut. Leurs calculs ont été vérifiés sur tous les mots binaires de longueur au plus 9. Les cinq états du produit et toutes leurs transitions concordent avec la construction.
- Pour les 4 096 automates à deux états sur deux lettres, tous choix d'états initiaux et finaux compris, les 31 mots de longueur au plus 4 ont été testés. Pour un degré $d$, le produit donne bien $d(d-1)$ couples ordonnés distincts. Les tests « au moins » et « exactement » concordent avec le comptage direct pour les seuils 1, 2 et 3.
- Les deux constructions de $L_n$ ont été comparées à sa définition pour $n$ de 1 à 6 sur les mots binaires de longueur au plus 9. Le suffixe séparateur a aussi été vérifié pour chaque paire de mots distincts de longueur $n$ dans cette plage.
- Les automates de $K_n$ ont été vérifiés pour des alphabets de 0 à 3 lettres jusqu'à la longueur 7. Pour $n$ de 1 à 6, l'identité sur les différences de colonnes a été testée coefficient par coefficient et le rang de $M_n$ contrôlé par élimination exacte.

## Contrôle éditorial

Chaque version contient 34 titres de questions et 34 solutions, précédés de la présentation et suivis du bilan. Les 49 indications du guidé sont placées avant les solutions, à raison d'une à trois par question. Le guidé est environ deux fois plus long que le brut. Les délimiteurs mathématiques sont appariés, chaque bloc contient une seule relation principale et les matrices utilisent `pmatrix`. Aucun caractère de contrôle autre que les sauts de ligne n'est présent. Le lot contient uniquement les deux corrigés et cette revue.
