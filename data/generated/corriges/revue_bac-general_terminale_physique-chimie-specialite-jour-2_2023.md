# Bac général Terminale — Physique-chimie (spécialité) — jour 2 2023 · Revue

## Périmètre

Les deux corrigés de l’épreuve 23-PYCJ2ME1 ont été rédigés après lecture intégrale des neuf pages de `sujet.txt`. Le `sujet.pdf` du même dossier a permis de vérifier les schémas, les tracés et l’extrait de programme. La revue porte sur ces deux rédactions originales et couvre les 31 questions, réparties en 13, 9 et 9 questions.

## Limites du texte extrait et contrôles dans le PDF

| Passage | Limite du texte extrait | Démarche et résultat vérifié |
| --- | --- | --- |
| Exercice 1, Q1, p. 2 | Les symboles et les lettres A et B subsistent. Le détail des liaisons et des entourages manque. | Le PDF confirme l’hydroxyle terminal pour A et l’ester cyclique pour B. La formule semi-développée est restituée par un schéma textuel et concorde avec la formule brute. |
| Exercice 1, Q2, figure 1, p. 2 | Le tableau de référence est lisible et le spectre manque. | Sur le PDF, la bande large O–H et l’absorption dans le domaine C–H sont repérables. La forte absorption vers $1\,670\,\mathrm{cm^{-1}}$ tombe dans le recouvrement des plages C=C et C=O. L’autre minimum, vers $1\,750\,\mathrm{cm^{-1}}$, est légèrement au-dessus de la plage C=O tabulée. Les positions sont des lectures approchées et les domaines du tableau ne suffisent pas à attribuer séparément les absorptions dans cette région. |
| Exercice 1, Q12 et Q13, figure 2, p. 4 | Les axes et la légende sont lisibles. Les tracés nécessaires pour estimer les pentes manquent. | La vitesse initiale est l’opposé de la pente de la tangente à la courbe de $28\,^\circ\mathrm C$. Son prolongement donne une intersection avec l’axe des temps vers $22\,\mathrm s$, soit une vitesse d’environ $5\times10^{-6}\,\mathrm{mol\cdot L^{-1}\cdot s^{-1}}$. Le PDF confirme une pente initiale plus marquée à $40\,^\circ\mathrm C$ et l’aplatissement des courbes au cours du temps. |
| Exercice 2, Q1 à Q5, figure 1, p. 5 | Certains glyphes de vecteurs sont dégradés et le tracé de la trajectoire est absent. | Les équations se déduisent des axes et des conditions initiales de l’énoncé. Le schéma du PDF confirme le sens ascendant de $Oz$, l’angle compté depuis l’horizontale et le retour à l’altitude de départ dans le modèle. |
| Exercice 3, figure 1, p. 7, et circuit RC, p. 8 | Les armatures et les connexions du circuit ne sont pas restituées. | La géométrie et le montage en série sont décrits dans le texte. Le PDF confirme l’écartement des armatures et les conventions des flèches de courant et de tension employées à Q2. |
| Exercice 3, Q1, Q6 et Q9, figure 2, p. 7 | Les graduations subsistent, mais la courbe d’étalonnage est absente. | Le calcul à partir du texte donne une permittivité minimale de $8{,}7\times10^{-11}\,\mathrm{F\cdot m^{-1}}$ et une permittivité mesurée de $1{,}3\times10^{-10}\,\mathrm{F\cdot m^{-1}}$. La courbe du PDF confirme le sens croissant et les lectures approchées d’environ $14\,\%$ et $21\,\%$. |
| Exercice 3, Q7 à Q9, p. 9 | La ligne 5 est à compléter. L’extrait comporte aussi une déclaration `float tension` et l’affichage est libellé en millisecondes. | Le PDF confirme ces particularités. La réponse à Q8 complète la ligne 5 en syntaxe Python. En Python standard, `time.time()` donne un temps en secondes et l’affichage en millisecondes demande une conversion. Pour Q9, les corrigés utilisent l’unité explicitement donnée avec le résultat affiché. |

## Points contrôlés

- **Exercice 1, Q5 et Q6.** L’avancement final vaut environ $2{,}2\,\%$ de l’avancement maximal. Le calcul de $K_A$ tient compte de l’acide restant et de la concentration standard. Il donne un $\mathrm{p}K_A$ d’environ $4{,}25$ avant l’arrondi demandé.
- **Exercice 1, Q8 à Q11.** Le coefficient 2 intervient au titrage du diiode restant. Le bilan de l’étape 1 est ensuite un pour un. Le facteur 5 entre le prélèvement et la fiole mène à $147{,}4\,\mathrm{mg}$ par kiwi avant arrondi. Les demi-équations de Q11 conservent les atomes et les charges.
- **Exercice 2, Q4 à Q9.** La date de réception se déduit de l’altitude. La date du sommet se déduit de la vitesse verticale. Les valeurs d’environ $1{,}0\,\mathrm m$ et $0{,}50\,\mathrm m$ correspondent respectivement aux départs à $90^\circ$ et à $45^\circ$, pour une même vitesse initiale.
- **Exercice 3, Q5 à Q9.** Le seuil d’acquisition prend dix intervalles de mesure, soit environ $192\,\mu\mathrm{s}$ avant arrondi. Ce temps est conservé pour calculer la permittivité minimale. La teneur du sol testé, environ $21\,\%$, est en dessous du seuil de $24\,\%$ donné pour une croissance normale.

## Contrôles de forme

Les numéros de question recommencent à Q1 dans chaque exercice, comme sur le sujet. Chaque question comporte une solution dans les deux versions et au moins une indication placée avant la solution dans le guide. L’encodage UTF-8, les en-têtes exacts, les délimiteurs mathématiques et la présence d’une seule relation par bloc ont été contrôlés. Les formules ont été vérifiées avec KaTeX. Le guide est plus de deux fois plus long que le brut en nombre de caractères.
