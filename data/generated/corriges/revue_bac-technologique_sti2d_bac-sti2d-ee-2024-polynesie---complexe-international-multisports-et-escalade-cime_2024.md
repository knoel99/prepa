# Revue — Bac technologique STI2D — Bac STI2D EE 2024 Polynésie - Complexe International Multisports et Escalade CIME 2024

## Périmètre de la relecture

Rédaction originale, sans copie IA source à corriger. L'extraction texte du sujet (1 462 lignes, 38 pages) a été lue en entier : partie commune (27 questions, Q1.1 à Q5.5) et partie spécifique EE (15 questions, QA.1 à QC.4), soit 42 questions traitées dans l'ordre et la numérotation du sujet, dans le brut comme dans le guidé. Les figures absentes de l'extraction ont été lues sur les pages du PDF du même sujet présent dans le dépôt. Aucun rapport de jury n'est disponible pour cette épreuve : les deux encadrés `[!JURY]` du guidé énoncent des exigences générales, sans citation ni attribution.

## Limites de l'extraction et contrôle des figures

| Question | Limite du texte et vérification dans le PDF local |
|---|---|
| Q1.1 | Le DT1 (diagrammes SysML) est une image : bloc « problem », « Finalité » et cas d'utilisation relus sur la page 13. |
| Q2.3 | La charge F = 19 600 N et la longueur de 12 m ne figurent que sur la figure 3 (page 7). |
| Q3.1 | Le DR3, illisible en texte, a été relu : ligne Tennis préremplie (2 ou 4, 25, 100, 500, 18, 9 000, 9 100), effectifs Escalade 4 et 3 000 spectateurs. |
| Q3.3 | Le tableau du DT5 est désordonné dans l'extraction ; la page 15 associe 4 m·s⁻¹ à la colonne « Salle de sport ». |
| Q4.2 | Puissance linéique, densité de DEL et longueur de 5 m confirmées dans le tableau du DT7. |
| Q4.3 | Le DT10 (résistances de tirage de 10 kΩ vers 5 V, boutons vers la masse) n'existe qu'en image. |
| Q4.4 | Le DR5 a été relu pour situer les cases vides : cinq losanges, deux cases par branche, deux cases dans le programme d'interruption. |
| Q5.3 à Q5.5 | Les adresses du DT12 (172.16.2.1, .2, .3, .100, .200, et 172.16.1.1 à .3, serveur DHCP 172.16.1.100) sont lues sur le schéma, tourné d'un quart de tour. |
| Q5.4 | La capture du DT13, éclatée dans l'extraction, a été relue octet par octet : MAC source 54:BF:64:87:72:97, IP source AC.10.01.0A, IP destination AC.10.01.C8. |
| QA.1 | Les blocs du DTS1 et la structure du DRS1 (quatre fonctions, quatre liaisons) sont des images. |
| QA.3, QA.4 | Valeurs simulées lues sur le DTS2 : rendement du hacheur 90 %, 23,8 V et 39,1 A au moteur droit, 15,6 rad·s⁻¹, 149 tr·min⁻¹, 22,2 N·m. |
| QA.6 | Le couple exigé Cmot = 22,4 N·m (exigence Id 2.12) et le diamètre des roues motrices (355 mm, Id 2.10) sont lus sur le DTS3, en petits caractères. |

## Choix d'interprétation à signaler

- **Q1.4** : la consommation « par passager » est calculée pour des véhicules pleins (61 et 7 places). La valeur au remplissage réel des cars (0,070 kWhep·km⁻¹) est donnée en complément ; elle ne change pas la conclusion.
- **Q2.3** : g = 9,81 m·s⁻². La valeur 9,8, cohérente avec F = 19 600 N = 2 000 × 9,8, ne modifie que le quatrième chiffre.
- **Q2.5** : les « performances mécaniques » sont classées par la limite élastique (acier, béton, bois), ce qui donne 7, 6 et 5 points et justifie le terme « compromis » de la Q2.6. Le classement par la réserve de résistance R_e/σ est donné en variante : le bois reste en tête.
- **Q3.1** : les effectifs des sports collectifs comptent deux équipes (34 au basket, 28 au handball), puisqu'un match en oppose deux. Le DT3 ne précise pas s'il donne des effectifs par équipe ou par match ; les valeurs pour une seule équipe sont indiquées. Le volume retenu (54 100 m³·h⁻¹, escalade) ne dépend pas de ce choix.
- **QA.1** : roues et réducteur sont regroupés dans « Transmettre », d'où une sortie en translation (force, vitesse linéaire), que suggère la liste de grandeurs de la question. La variante réducteur seul (sortie en rotation) est mentionnée.
- **QB.3** : la marche arrière est représentée par des créneaux de −24 V et 0 V, conformément à la relation ⟨V⟩ = αU du DTS5 appliquée à une tension inversée ; la vitesse est supposée proportionnelle à la tension moyenne (22,5 V pour 10 km·h⁻¹).
- **QC.4** : la durée de match de référence est celle de toute l'étude (50 min avec prolongations). La conclusion positive est nuancée pour un match de 40 min et pour la fin de charge à courant décroissant.

## Vérification des calculs

Toutes les applications numériques ont été refaites à la main, valeurs intermédiaires non arrondies : 56,73 L et 38,688 kWh ; 215,57 € et 103,71 € ; 3,186 kWhep·km⁻¹ ; 1 185,3 et 1 716,8 kWhep ; 524,1 kg eq CO₂ ; masses 619,2, 753,6 et 4 800 kg ; contraintes 0,2140, 3,374 et 0,4168 MPa ; v = 2,330 m·s⁻¹ ; puissances des rubans 1 248, 2 064, 1 736 et 1 176 W ; 1 680 W·h, 2 016,8 W, 1 815,1 W, 930,58 W ; 771,69 et 723,46 W·h ; α = 0,9375 et 0,3 ; 83,33 A et 0,798 h.

## Coquilles du sujet, sans incidence sur les réponses

- Unité « 20,8 KW⋅h » (pour kW·h) dans le tableau des modes de transport.
- Légende du DT13 « Internet Message Control Protocol » au lieu de « Internet Control Message Protocol » (la page 12 donne le bon nom).
- Numéro de sujet tronqué « 4-2D2IDEEPO1 » en pied de la page 37.
