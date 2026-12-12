# Revue du corrigé — Bac technologique STI2D, MobyPost hydrogène, Polynésie 2022

## Périmètre de la relecture

Rédaction originale à partir du sujet 22-2D2IDSINPO1. Le fichier sujet.txt a été lu en entier et les figures utiles ont été consultées dans le sujet.pdf du même dossier. Les références de pages ci-dessous suivent la pagination imprimée. Les deux versions couvrent les 34 questions en incluant les deux choix de la partie commune et les trois parties de la spécialité SIN.

## Limites de l’extraction texte

| Questions | Données absentes ou incomplètes dans le texte | Vérification dans le PDF |
| --- | --- | --- |
| Q1.2 et Q1.3 | Valeurs du graphique de demande et filières de production | DT1.2 et DT1.3, p. 12–13. Les six tranches de 2050 totalisent 579 Mt/an, dont 165 Mt/an pour la mobilité. |
| Q2.1 à Q2.3 | Technologies de stockage, caractéristiques des réservoirs et bloc de production | DT1.4 et DT1.5, p. 14–15. Le diagramme indique 850 L à 28 bar pour le réservoir gazeux, 5 L et 3 bar dans le bloc des deux réservoirs à hydrure, ainsi qu’un électrolyseur PEM. |
| Q3.1 à Q3.5 | Puissance, consommation spécifique, courbe de rendement et emplacements du Sankey | DT1.6 à DT1.8, p. 16–18, et DR1.1, p. 25. La lecture à puissance nominale est d’environ 52 %. Les quatre valeurs à reporter ont été repérées sur les flux. |
| Q4.2 et Q4.5 | Masses des composants et tableau comparatif des motorisations | DT1.12 et DT1.13, p. 22–23. Le bilan de masse du DR1.2 laisse 52,9 kg pour les hydrures. Les avantages sont attribués au comparatif du sujet. |
| Q5.1, Q5.3 et Q5.4 | Irradiation mensuelle, consommation de la pile du refuge et périmètre du rendement de 72 % | DT1.14 et DT1.15, p. 23–24, et schéma p. 10. Le minimum sur la saison ouverte est celui de septembre. Les 72 % s’appliquent après la pile. |
| QA.1, QA.3 et QA.4 | Calibres du GS75000, résolution du CAN et structure du document réponse | DT2.2, p. 35, et DR2.1, p. 42. Le corrigé suit le modèle du dossier, sur 12 bits avec un calibre de 0 à 5 V. |
| QB.1 à QB.4 | Requête, réponse, adresses du synoptique et branches de l’algorigramme | P. 30–31, DT2.3 à DT2.7 et DR2.1. Les octets utiles ont été relevés sur les deux trames et les quatre tests sont donnés avec leurs branches. |
| QC.1 et QC.2 | Masque sur le synoptique et adresse IPv4 de la tablette | DT2.3, p. 36, et capture p. 32. Le réseau est 10.10.2.0/24 et la tablette reçoit 10.10.2.193. |

## Points d’interprétation

- **Q1.1.** La valeur de 60 % est celle donnée par le DT1.1. Les réponses l’attribuent au document de l’épreuve et distinguent cet horizon mondial de l’objectif propre à La Poste.
- **Q2.2.** Le DT1.5 donne 5 L dans le bloc intitulé « 2 réservoirs à hydrure ». La figure ne précise pas si ce volume est unitaire ou cumulé. Les réponses reportent la valeur telle qu’elle est libellée.
- **Q3.2 à Q3.4.** Les repères imprimés sur le Sankey sont Q2.6, Q2.7 et Q2.8. Ils correspondent aux questions 3.2, 3.3 et 3.4 du questionnaire. Les réponses repèrent les cases par les flux « Électricité initiale », « Détente », « Électricité PàC » et « Pertes PàC ».
- **Q4.4.** Les 128 km sont calculés avec les énergies utiles imposées dans la question et le parcours de référence. La mise en situation rapporte séparément 40 à 50 km pour les véhicules expérimentés.
- **Q5.2 à Q5.5.** L’irradiation du DT1.14 est une moyenne journalière par mois. L’autonomie de 9,3 jours est celle de la réserve d’H₂ pleine, sans nouvel apport solaire ni crédit de charge initiale des batteries, que le sujet ne chiffre pas. Le dimensionnement proposé à la Q5.5 suppose que la réserve accrue peut être constituée pendant la fermeture.
- **QA.3.** Le calcul prend un pas de quantification de 5 V sur 4 096 niveaux. Une interpolation entre les deux codes extrêmes utilise 4 095 intervalles et donne 0,650 V. Les deux conventions donnent 0,65 V au centième.
- **QB.1 à QB.3.** Le port de destination visible dans la requête (`01 24`) diffère du port 502 annoncé au DT2.4 et porté par la réponse (`01 F6`). Cette discordance concerne l’en-tête TCP. Les champs IPv4, la fonction, le registre et le dernier octet de pression se lisent directement dans les captures.
- **QB.4.** Le texte cite le seuil haut ou le retour des heures de jour pour l’arrêt. Le DR2.1 envoie également un jour hors semaine vers l’arrêt. Le corrigé suit les branches imprimées et traduit « a atteint 27 bar » par un seuil supérieur ou égal à 27 bar.

## Vérification des réponses

Les bilans d’énergie ont été recalculés avec leurs unités et leurs rendements respectifs. Les valeurs imposées pour la suite de l’épreuve sont reprises aux Q3.2, Q4.4 et QA.5. Les réponses aux documents DR1.1, DR1.2, DR2.1, DR2.2 et DR2.3 sont transcrites de façon à pouvoir les reporter sur leurs cases, leurs lignes ou leur code.
