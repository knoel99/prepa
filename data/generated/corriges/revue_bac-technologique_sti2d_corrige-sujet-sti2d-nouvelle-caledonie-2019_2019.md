# Bac technologique STI2D — Nouvelle-Calédonie 2019 · Revue du corrigé

## Périmètre de la relecture

Le fichier `data/sources/annales/bac-technologique_sti2d_corrige-sujet-sti2d-nouvelle-caledonie-2019_2019/sujet.txt` a été lu intégralement, de la couverture au DR5. Il contient les questions de l’épreuve 19ET2D et des éléments de correction. Le PDF du même dossier compte 14 pages. Les deux versions rédigées traitent **25 questions en partie 1 et 6 en partie 2**, dans l’ordre du document.

L’énoncé de la même session, conservé sous `data/sources/annales/bac-technologique_sti2d_sti2d-nouvelle-caledonie-2019_2019/`, a servi à vérifier les données techniques, les figures et les cases préremplies. Son titre, son code 19ET2D, l’aménagement de Romanche-Gavet et la numérotation concordent. Cette comparaison permet notamment de distinguer les mesures fournies des réponses ajoutées sur le DR3.

## Corrections et conventions retenues

| Questions | Nature et importance | Vérification et décision |
|---|---|---|
| Q1.1 à Q1.4 | Précision documentaire | Le DT1 situe trois accès pour les kayaks et décrit un sentier d’environ 9 km. Le DT7 explique la sélectivité des ralentisseurs et l’emprise de la rivière artificielle. La passe à bassins a un inconvénient visuel que la conclusion du DR1 minimise. |
| Q1.3 | Barème atypique, incidence faible | Le DR1 vierge contient déjà +2 pour l’espace occupé par les écluses et ascenseurs et −2 pour le coût de la rivière artificielle. La règle de +1 ou −1 s’applique aux deux lignes à remplir. Les sommes sont 4, 2, 1 et 1. |
| Q1.5 et Q1.6 | Renvoi erroné, mineur | Le renvoi marginal au DR1 en Q1.6 concerne en réalité le DR2. Les étiquettes du schéma associent 0,94 aux turbines et 0,95 aux alternateurs. Les 95 MW électriques correspondent aux deux groupes réunis. |
| Q1.8 | Lecture graphique ambiguë | La correction admet aussi septembre à la lecture du graphique. La donnée de 39 m³/s du DR3 est inférieure au plafond de 41 m³/s. Seuls mai, juin, juillet et août sont retenus. |
| Q1.10 à Q1.12 | Arrondi intermédiaire, mineur | Le rendement de l’amenée vaut environ 0,96885 avant arrondi. Avec 0,97 sur le DR2, le produit des rendements vaut 0,86621, reporté à 0,866. Le rapport direct des puissances donne environ 0,86518. Les deux calculs conduisent à 95 MW au mégawatt près. |
| Q1.13 | Incohérence des données, incidence sur le total | En janvier, le rapport de 29,83 MW à 34,82 MW donne environ 0,857. Le rendement commun de 0,866 ne reproduit donc pas toutes les cases imprimées. La cause de cet écart n’est pas précisée. On conserve les huit énergies de l’énoncé et on remplit les quatre mois manquants. |
| Q1.14 | Conclusion à préciser | La comparaison à 405 GWh donne un gain de 160,997 GWh, soit 39,8 % de production supplémentaire. Aucune énergie hydraulique d’entrée des anciennes centrales n’est donnée pour chiffrer une variation de rendement. |
| Q1.16 à Q1.18 | Changement de donnée explicite | Le courant maximal interpolé est de 8,10 mA. La consigne suivante impose 8 mA pour la conversion. Avec un zéro à 4 mA, le code vaut 256 sur dix bits. |
| Q1.20 | Troncature, mineure | Le calcul donne environ 22,7556 pas par degré et 0,043945° par pas. Les arrondis retenus sont 22,76 et 0,044°, sans effet sur la conclusion. |
| Q1.21 | Formulation ambiguë | La figure 5 cote le bus à 900 m. Les longueurs de 500 m et de 1 000 m encadrent cette distance dans le tableau des débits autorisés. |
| Q1.23 à Q1.25 | Interprétation déterminante | Le texte parle de « Temps minimum ». La recherche du cas le plus long et la conclusion fournie conduisent à comprendre 20 ms comme un délai maximal. Les dix trames prennent 17,28 ms dans le modèle de la figure 6. Ce temps ne constitue pas une borne garantie en présence d’attentes, de bits supplémentaires ou de réémissions. |
| Q2.3 | **Erreur majeure de repérage** | Le DR5 corrigé imprime 227 kN en A et 643 kN en B. Les supports et les flèches de son propre triangle imposent l’attribution inverse. La vérification graphique est détaillée ci-dessous. |
| Q2.4 | Arrondi prématuré, mineur | La section tronquée à 0,0078 m² dans la source conduit à 19,23 MPa et à 11,44. Avec la section circulaire conservée jusqu’au calcul final, on obtient 19,1 MPa et un coefficient de 11,5. |
| Q2.5 et Q2.6 | Marge de pression, mineure | La pression calculée sur la section annulaire vaut environ 8,526 MPa. L’écart avec 12 MPa est de 3,474 MPa, soit 34,7 bar à un dixième de bar près. La source indique 30 bar. Le verdict de dimensionnement reste inchangé. |

## Contrôle du bilan annuel

Les huit cases imprimées du DR3 totalisent 292 397 MWh. Les quatre mois à plein débit apportent chacun 68 400 MWh sur la base de 30 jours de 24 heures. Le total vérifié de **565 997 MWh** est celui de la correction fournie. Recalculer les douze mois à partir d’un rendement constant produirait un autre total et remplacerait des données de l’énoncé.

## Figures et limites de lecture

- **DT1, DT3 et figure 3.** La carte des loisirs et les exigences se lisent aux pages 12 et 15 du PDF de l’énoncé complet. La figure 3 est visible page 3 du PDF corrigé. Les hauteurs de barres proches du seuil ont été contrôlées avec le DR3.
- **DR2 et DR4.** L’extraction a séparé les nombres des flèches du DR2 et laissé le DR4 sans ses composants. Les pages 11 et 13 du PDF corrigé permettent d’identifier les puissances, les trois rendements et les cinq fonctions. Les groupes du DR4 ont été restitués en tableau.
- **DT9 et figures 5 et 6.** Les pages 19 et 8 de l’énoncé complet confirment la définition du quantum, la longueur du bus et les sept champs de la trame. Le DR4 donne les dix bits du convertisseur.
- **DR5.** L’extraction conserve la consigne d’échelle mais perd les positions relatives des points et le sens des flèches. Le DR5 vierge (page 25 de l’énoncé complet) permet de construire la droite passant par A et par le point de concours des deux autres supports. Le DR5 corrigé (page 14) donne le sens de la poussée. Les tracés sont décrits et les mesures restent approchées.

### Contrôle graphique et mécanique des efforts du DR5

Sur le triangle de la page 14, le segment horizontal de 5,67 cm représente 567 kN vers la gauche. Le côté presque vertical, parallèle au vérin, mesure environ 2,27 cm et porte la flèche de la traction en B. Le grand côté oblique, parallèle à la réaction du pivot, mesure environ 6,42 cm et porte la flèche de la réaction en A. À la précision d’un tracé à la règle, cela donne **environ 230 kN en B et 640 kN en A**.

La poussée de l’eau et la composante horizontale de la traction en B sont toutes deux dirigées vers la gauche. La composante horizontale de la réaction en A doit donc à elle seule dépasser 567 kN vers la droite. Une réaction totale de 227 kN en A est impossible. Pour les Q2.4 à Q2.6, la consigne réintroduit le poids et fixe un nouvel effort total de 300 kN en B, soit 150 kN par vérin.

Les cinq documents réponse sont ainsi couverts sans attribuer au dessin une précision supérieure à celle de sa lecture. Aucune question n’est laissée sans solution.
