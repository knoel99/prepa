# ENS PC — Informatique 2005 · Revue

## Source et couverture

Lecture intégrale de `data/sources/annales/ens_pc_informatique_2005/sujet.txt`. Cette notice de 680 octets donne la provenance et le lien du cahier commun, sans en reproduire les questions. Le champ `lien_source` coïncide avec l’adresse de l’entrée « ENS, MP-PC, Informatique, 2005 » du registre `src/bellecopie/corpus/banques_donnees/ens_informatique_2005.py`.

Les six pages de `data/sources/annales/ens_mp-pc_informatique_2005/sujet.pdf` ont été lues intégralement, sur le scan local. La couverture ULC 521 confirme la filière PC, groupe I, les ENS de Paris et de Lyon, la durée de quatre heures et l’interdiction de la calculatrice. L’épreuve distincte de mathématiques-informatique est exclue.

**La figure 1 est lisible sur la page 3 du scan.** Les deux pseudo-programmes, absents de l’extraction textuelle, ont pu être suivis ligne par ligne. Les traces des Q1.2 et Q1.3 ne comportent donc aucune valeur conjecturale.

Les deux versions traitent Q1.1 à Q1.3, Q2.1 à Q2.2 et Q3.1 à Q3.6, avec tous leurs sous-items. Le pseudo-code français est conforme au choix de langage laissé en page 2. Les corrigés et la revue du cahier commun `ens_mp-pc_informatique_2005` ont servi de comparaison lors de la relecture. La présente rédaction utilise notamment un calcul de racine par les bords et une preuve de Q3.6.4 par insertion des circuits en ordre décroissant. Aucun rapport de jury n’a été utilisé.

## Points contrôlés à la relecture

| Question | Risque et importance | Traitement retenu |
| --- | --- | --- |
| Q1.1 | Confondre comparaison des longueurs et ordre lexicographique changerait la permutation. | `compare` teste l’ordre large et consulte les longueurs pour départager les mots seulement si aucun écart de lettres n’a décidé de l’ordre. |
| Q1.2 et Q1.3 | Une insertion du mauvais côté de la file invaliderait la preuve du tri. | Les indices entrent en queue des paquets. Les mots de longueur $j$ entrent en tête de la file avant la passe $j$. Les lettres distinctes de `Présent[j]` sont réunies en ordre croissant. |
| Q2.1 | La récurrence du mot infini est donnée par ses premiers termes. | La règle de prolongement retenue est explicitée. Chaque entier représente une lettre. La paire de fermeture devient interne au passage suivant. |
| Q2.2 | L’arrêt de la marche ne prouve pas à lui seul que tous les arcs ont servi. | Le bilan des arrivées et des départs prouve la fermeture. La récurrence utilise ensuite le choix maximal, en isolant la fenêtre initiale imposée. |
| Q3.1 à Q3.3 | Un décalage linéaire peut laisser une dernière copie incomplète. | Le pseudo-programme contrôle la divisibilité. La preuve explique pourquoi le mot entier doit être rendu si ce test échoue. |
| Q3.4 et Q3.5 | Si un suffixe est aussi préfixe, une comparaison de mots peut se décider par épuisement. | Le critère strict des suffixes traite ce cas par une seconde rotation. Dans l’étude des préprimaires, la comparaison tronquée est large jusqu’à l’augmentation de la dernière lettre. |
| Q3.6.1 à Q3.6.3 | L’ordre des extensions pourrait masquer la position d’un préfixe propre. | La comparaison au premier écart et l’unicité du primaire associé prouvent la conservation de l’ordre, y compris pour deux longueurs différentes. |
| Q3.6.4 | Le décompte des lettres ne garantit ni la couverture des fenêtres ni le minimum parmi les coupures possibles. | L’insertion des circuits donne le mot demandé. L’ordre des sorties puis l’étude des fenêtres de fermeture excluent tout premier écart favorable à un autre cycle. |

Une ambiguïté mineure de rédaction a été levée dans la preuve finale. Les contextes distincts sont ceux qui précèdent chacune des $n$ premières émissions de zéro. La boucle $0^n$ laisse ensuite le contexte inchangé.

## Conventions et limites

- Pour $n=1$, le contexte est vide. Pour $k=1$, le mot cyclique $0$ est répété autant que nécessaire. Cette convention de lecture circulaire donne un sens à la définition même lorsque $n-1$ excède la longueur du cycle.
- En Q2.2.2(b), l’expression « $n-r$ zéros » a un sens pour $r$ de 1 à $n$. Le dernier rang couvre toutes les fenêtres.
- Les coûts des primitives de listes sont ceux fixés par le sujet. Les variantes par codage en base $k$ comptent les opérations sur des indices de tableau à coût unitaire. La vérification par comparaisons et la fonction `suivant` par parcours des fenêtres sont également données.
- En Q3.4, le mot entier est admis explicitement parmi les fins candidates pour identifier le dernier facteur dans le cas d’une factorisation à un seul terme. Les comparaisons strictes de primarité portent toujours sur les suffixes propres.

## Vérifications locales

Les contrôles numériques ont été effectués en mémoire sur des transcriptions des algorithmes. Ils complètent les démonstrations.

- **Tri.** Reproduction des paquets et des files de la figure 1 sur les deux exemples. Les permutations finales sont `(2, 4, 5, 3, 1)` et `(2, 3, 4, 1)`. Le tri à longueurs variables a aussi été comparé au tri lexicographique stable sur les 2 744 triplets ordonnés de mots binaires de longueurs 1 à 3, répétitions admises.
- **Racine.** Sur 31 682 mots, comparaison du calcul des bords à la recherche du premier décalage positif fixant le mot dans sa double copie. Le contrôle couvre les mots binaires jusqu’à la longueur 13, ternaires jusqu’à 8 et quaternaires jusqu’à 6.
- **Cycles et successeur.** Pour 29 couples de paramètres, comparaison du successeur aux extensions des primaires déterminés par rotation directe. Vérification des fenêtres cycliques, des insertions et de l’ordre des sorties. Les deux constructions gloutonnes de Q2.2 donnent les mêmes mots. Les ordres vont de 1 à 7 en unaire, de 1 à 11 en binaire, de 1 à 7 en ternaire et de 1 à 5 en quaternaire.
- **Minimalité.** Une recherche indépendante des parcours fermés, par essais des lettres en ordre croissant avec retour sur échec, retrouve la concaténation minimale dans 12 cas. Les ordres testés vont de 1 à 5 sur deux lettres, de 1 à 3 sur trois lettres, puis de 1 à 2 sur quatre et cinq lettres.
- **Forme.** Onze titres de question et onze solutions dans chaque version. Les 29 indications du guidé précèdent les solutions correspondantes. Le guidé représente environ 1,96 fois la taille du brut en caractères. Contrôle des en-têtes, de l’encodage, des délimiteurs et du rendu KaTeX des deux corrigés.

Aucun écart de résultat n’a subsisté à l’issue de ces vérifications.
