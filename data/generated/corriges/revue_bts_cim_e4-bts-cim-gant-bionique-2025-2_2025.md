# BTS CIM — Gant bionique 2025 · Revue du corrigé de l'épreuve E4

## Périmètre et sources

Il s'agit d'une rédaction originale des solutions de **Q1 à Q36**. La revue porte sur le rapprochement des deux corrigés avec le sujet, les mesures graphiques et les vérifications numériques. Aucune copie de candidat ni aucun barème officiel n'est pris comme référence.

- Le fichier `data/sources/annales/bts_cim_e4-bts-cim-gant-bionique-2025-2_2025/sujet.txt` a été lu en entier. Il contient les huit pages de travail et les cinq documents réponses avec leurs pages de garde. Le fichier `sujet.pdf` du même dossier fournit les tracés et les schémas absents de l'extraction.
- Les fiches DT1 à DT16 manquent dans cette édition. Elles figurent aux pages 3 à 18 du fichier local `data/sources/annales/bts_cim_e4-bts-cim-gant-bionique-2025_2025/sujet.pdf`. La comparaison des quinze dernières pages de sa version texte avec le sujet demandé ne fait apparaître qu'une ligne vide de différence sur la page de garde. Les rendus des cinq DR concordent également, page par page.
- Les exemples publiés ont servi uniquement à la présentation. Les valeurs numériques proviennent de l'énoncé, des documents de cette session et des calculs explicités dans les solutions.

## Points majeurs à signaler

**Q6 — Propriété mécanique manquante.** À 15 N, la contrainte de traction vaut environ 76,4 MPa. Elle atteint 80,2 MPa à la borne supérieure de la tolérance. La colonne du DT8 intitulée « Résistance à la traction » fournit 3,6 GPa pour le HMPE. Employer cette donnée comme limite élastique serait injustifié. Les corrigés distinguent la tenue en traction simple vis-à-vis de la rupture et la condition sur la limite élastique. Il manque la valeur de cette dernière pour conclure sur la déformation permanente.

**Q26 — Incompatibilité des nombres de tours.** Les 150 mm de course et le pas de 2 mm confirment 75 tours de vis. Les poulies de 21 et 40 dents conduisent alors à 142,86 tours moteur environ, soit près de 73 143 impulsions par voie. Le TD6 indique explicitement 155 tours moteur. Les deux versions répondent donc **79 360 impulsions sur A ou sur B** pour la question posée et signalent la divergence avec la transmission étudiée. Le comptage porte sur une seule voie, sans multiplication par quatre.

**Q28 — Recouvrement de deux lignes du DT16.** Dans l'ordre PHASE, ENABLE, MODE, nSLEEP, le freinage lent est donné par `X 0 1 1`. La dernière ligne attribue aussi la combinaison `0 0 1 1` à un freinage rapide. Le remplissage proposé retient **`1 0 1 1`** pendant l'arrêt, combinaison sans ambiguïté. Les chronogrammes du DR4 et la convention de phase du DT14 ont été rapprochés pour les deux marches. B précède A au retour, A précède B au serrage.

## Lectures graphiques et choix de conception

**Q4 et Q5 — Précision du tracé.** Sur le DR1 à l'échelle 1/1, la longueur cumulée de segments suivant le milieu du trait vert donne environ 139,7 mm doigt ouvert et 55,7 mm doigt fermé. La lecture au millimètre conduit à 84 mm de déplacement. L'allongement de 0,92 mm est ajouté avant la majoration de 1,5. Les 128 mm résultent d'un arrondi par excès sur cette mesure. Le dessin ne garantit pas une précision au dixième de millimètre.

**Q7 — Portée qualitative du tableau.** Les colonnes reproduisent les critères du DR1. Le TD2 répète l'encombrement. Le DR1 inclut aussi la simplicité. Une case laissée vide peut désigner une propriété non documentée. La fiabilité de la vis à billes est une appréciation fondée sur la réduction du glissement. Elle est repérée par une étoile car le DT8 ne fournit aucun résultat d'essai de durée de vie.

**Q8 à Q14 — Contrôle des sens de transmission.** L'abaque du DT10 donne environ 0,96 pour le facteur 0,005 et l'angle de 7,26°. La formule utilisant l'angle de frottement donne 0,962. Le couple calculé sur la vis est voisin de 4,97 mN·m. Le TD3 fixe ensuite ce couple à 5 mN·m. Le rendement de la courroie de 0,95 intervient une seule fois, entre l'arbre moteur et la vis.

**Q15 à Q20 — Précision des courbes.** Le tableau du DR2 est rempli au point demandé de 3 mN·m et 6 200 tr/min. La droite approchée issue des données de catalogue conduit à 6 780 tr/min pour le CXR. Le tracé noir donne entre 6 800 et 6 900 tr/min, d'où la lecture de 6 850 tr/min. Le tracé rouge au blocage donne environ 2 A, contre 2,07 A par le calcul avec la résistance d'induit. Ces écarts ne changent ni le choix du moteur ni la vérification du courant de crête.

**Q21 — Proposition graphique.** Le Markdown restitue le dessin demandé par des croquis de principe, une description des surfaces de mise en position et des indications de montage. Les vues ne sont pas à l'échelle. Le palier fixe à l'avant, la platine réglable et la chape sont des choix de conception possibles. L'alésage de 3 mm de la poulie menée est choisi en comparant le diamètre du bout de vis à la portée cotée de 5 mm sur le DR3. Le profilé ne porte pas les cotes permettant d'imposer une taille unique de vis autotaraudeuse. Les dessins d'origine restent inchangés.

**Q22 à Q24 — Deux courants moyens.** Le calcul sur 18 s donne 6,5 C et 0,361 A. Les essais conduisent le sujet à imposer 0,40 A pour les 8 h de FC5. On obtient 3,20 Ah. Les trois modèles conviennent en capacité nominale. La RRC2054 a le plus petit volume enveloppe.

**Q31 — Égalités aux seuils.** Le TD7 omet les égalités et annonce l'alerte pour une charge strictement inférieure à 20 %. Le DR4 imprime un comparateur strict dans chacun des quatre losanges. La transcription conserve les seuils 828, 796, 767 et 736, ce qui affecte 736 au rouge. Pour réserver le rouge aux seuls codes strictement inférieurs à 736, le dernier test sur un entier devrait être `NCAN > 735`. Les codes de PORTB sont reproduits avec la notation imprimée, sans supposer une convention de programmation pour leur préfixe.

**Q32 à Q36 — Incertitude et câblage.** L'axe des résistances du DT15 est logarithmique. La lecture à 20 N est voisine de 0,75 kΩ. Pour une lecture comprise entre 0,70 et 0,80 kΩ, la borne calculée pour la résistance fixe varie entre 2,8 et 3,2 kΩ. Le choix nominal E12 reste 2,7 kΩ. Aucune tolérance supplémentaire n'est imposée. Les résistances de 56 kΩ du DR5 appartiennent à un autre circuit. Leur affectation suit le dessin, avec le bouton « + » sur PA0 et le bouton « − » sur PA1.

## Contrôles de forme

Les deux textes suivent les cinq problématiques dans l'ordre et contiennent chacun **36 solutions**. Le guidé comporte **55 indications** et représente environ **2,10 fois** la longueur du brut en caractères. Le rendu local confirme le repli de chaque solution guidée et la lecture des tableaux en colonnes fixes. Les formules ont été contrôlées avec KaTeX et chaque bloc contient une seule relation. Aucun document technique, fichier de métadonnées ou fichier de figure n'a été ajouté.
