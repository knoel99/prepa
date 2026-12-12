# Bac technologique STL — Épreuves écrites de spécialité hors mathématiques 2022 · Revue

## Périmètre

Relecture des deux corrigés rédigés à partir des 680 lignes de `sujet.txt` et des pages correspondantes de `sujet.pdf`, disponibles dans le même répertoire d’annales. Le sujet porte le code 22-TLSPCLME1. Les 45 solutions reprennent dans l’ordre les 16 questions communes, les 12 de A, les 10 de B et les 7 de C. Les titres suivent la numérotation Q1 à Q45 et chaque bloc indique aussi le repère imprimé sur le sujet.

## Limites de l’extraction et vérifications sur le PDF

| Repères | Éléments illisibles ou absents du texte | Lecture et traitement |
| --- | --- | --- |
| 1.1, 1.2, 1.7, 1.8 | Motif entouré, structures moléculaires et liaisons en perspective | Les pages 3 et 4 confirment l’ester cyclique, la réduction de l’aldéhyde en alcool primaire et l’inversion des deux centres. La formule étoilée est transcrite en schéma textuel. |
| 1.11 | Position du doublet sur le spectre du sodium | Sur le document 3, la lecture graphique donne environ $590\ \mathrm{nm}$. Le doublet y apparaît sous un seul trait. |
| 1.12 | Rayon, normale et graduations du document-réponse | La page 15 donne un angle d’incidence d’environ $40^\circ$ par rapport à la normale. La loi de Snell-Descartes donne $r\simeq25{,}2^\circ$. Les deux arcs et la direction du rayon réfracté sont décrits pour permettre la construction sur cette page. |
| 1.15 et 1.16 | Position des étapes sur le trajet du faisceau | Le document 4 place b après le polariseur et d après l’analyseur. L’extinction dans le cas racémique se déduit de leur croisement et de la compensation des rotations. |
| A3 à A5 | Exposants des constantes et volume dans le titre du tableau 5 | La page 6 confirme $K_{a1}=10^{-4{,}1}$, $K_e=10^{-14}$ et le repère $10^3$. Le tableau porte sur 100 mL de jus. |
| A6 à A11 | Indices et charges des espèces, exposants des concentrations et détail de la formule d’incertitude | Le document 6 donne $5{,}00\times10^{-3}\ \mathrm{mol\,L^{-1}}$ pour les deux solutions. Le document 7 confirme le diviseur $n-1$ de la variance et la division de l’écart-type par $\sqrt n$. Le facteur deux du thiosulfate a été vérifié dans l’équation 2. |
| B2 à B5, B7 à B10 | Unités, exposant et tracé des branches de l’algorigramme | Les documents 8 à 11 confirment la puissance de 320 W en marche, le transfert d’environ $3{,}4\times10^5\ \mathrm J$, l’étalonnage et les comparaisons strictes. |
| C1 à C4, C6 et C7 | Oscillations et fronts des salves, unités et notation du quotient de compatibilité | Le document 15 donne quatre périodes en environ $100\ \mathrm{\mu s}$. Le document 14 montre un décalage d’environ $20\ \mathrm{ms}$ entre émission et retour. Le document 16 précise que le seuil 2 est inclus. |

Les longueurs d’onde, angles et durées relevés sur les figures ont la précision des graduations imprimées. Les résultats liés à ces lectures sont donc donnés avec une approximation explicite.

## Points contrôlés

- **Quantités de matière et rendement.** La conversion de $80\,000\ \mathrm t$ en grammes précède la division par la masse molaire. Le rendement de $60\,\%$ conduit à une masse de glucose d’environ $1{,}36\times10^5\ \mathrm t$.
- **Dosage en retour.** Les huit volumes donnent une moyenne de $7{,}06875\ \mathrm{mL}$ et une incertitude-type d’environ $0{,}07315\ \mathrm{mL}$ avant arrondi. Le bilan utilise une mole de diiode par mole d’acide et deux moles de thiosulfate par mole de diiode restant. La masse calculée avant arrondi est d’environ $85{,}35\ \mathrm{mg}$ pour un verre de 150 mL.
- **Thermique.** La chaleur reçue par le refroidisseur est comptée positivement. Le calcul à partir des données non arrondies donne environ $94{,}12\ \mathrm W$ à travers la paroi et $17{,}65\ \mathrm{min}$ de marche par heure.
- **Niveaux.** L’écho est associé au début de la première salve. Les hauteurs obtenues sont d’environ $1{,}6\ \mathrm m$ par ultrasons et $1{,}70\ \mathrm m$ par pression. L’écart normalisé vaut environ 1, sous le seuil de compatibilité.

## Anomalies du sujet

- **B8 et B10, renvois erronés.** Aux lignes 22 et 30, le document 12 renvoie aux questions « 3.8 » et « 3.10 ». Les consignes correspondantes sont bien B8 et B10. Les corrigés reprennent ces deux repères.
- **B8 à B10, défaut d’exécution à la ligne 16.** Dans le code Arduino/C++ imprimé, `5/1023` effectue une division entière qui vaut zéro. Les réponses aux trois questions suivent l’étalonnage et l’algorigramme donnés. Pour une exécution du programme complet, la ligne 16 doit employer une division flottante, par exemple `TensionThermistance = (5.0f / 1023.0f) * analogRead(A1);`.
