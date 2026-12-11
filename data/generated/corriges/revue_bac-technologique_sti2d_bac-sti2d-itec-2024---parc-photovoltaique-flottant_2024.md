# Revue · Bac technologique STI2D — Bac STI2D ITEC 2024 - Parc photovoltaïque flottant 2024

*Relecture rédigée par IA, non officielle.*

**Rédaction** · Claude Opus 5.5 max · vitesse standard

## Périmètre

- Corrigé original, sans copie IA source à relire : la revue consigne les sources, les contrôles et les limites.
- Sujet lu en entier dans `sujet.txt` (45 questions : 28 en partie commune, 17 en partie spécifique ITEC). Les figures absentes du texte ont été lues sur `sujet.pdf` du même dossier : DT3, DT4, DT5, DT6, DT8, DT10, DT11, DT12, DT13, DR4, DR7, figure 5, schéma de principe de la partie A, DTS1, DTS2, DTS3, DTS4, DTS6, DTS7, DRS1, DRS2, DRS5.
- Pas de rapport de jury pour cette épreuve : aucun encadré `[!JURY]`.
- Toutes les questions sont traitées dans le brut et dans le guidé, dans la numérotation du sujet.

## Points d'attention et choix retenus

| Question | Nature | Gravité | Traitement |
|---|---|---|---|
| Q1.3, Q2.2, Q1.6 | DT3 (diagramme d'exigences) imprimé petit et tourné | Mineure | Seules les exigences lues avec certitude sont citées : Id 25 (moins de 50 % du plan d'eau), Id 1.3 (au moins 13 MWc après 25 ans), Id 22 et Id 23 (réchauffement des eaux, polluants). La valeur de l'exigence Id 24 (réduction de CO₂) n'est pas citée, faute de lecture sûre. |
| Q1.2 | Unité erronée dans le DR1 (« Tonnes de CO2 eq / MWh » pour une masse) | Mineure | Masses données en t CO₂eq, signalé dans le guidé. |
| Q1.5 | Note du parc au sol pour la température : « − » ou « 0 » défendables | Mineure | « − » retenu, justifié par le coefficient de température du DT5 (−0,27 %/°C). |
| Q2.5 | Signe de l'azimut | Mineure | Valeur de l'énoncé (15°) ; la convention de PVGIS (azimut compté depuis le sud, négatif vers l'est, soit −15° pour une orientation sud-est-sud) est indiquée en remarque. |
| Q2.7 | DR6 annonce « Dp (m) » avec des valeurs en centimètres (158, 205, 251 ; figure 4 en cm) | Moyenne | Conversion en mètres (1,58 ; 2,05 ; 2,51 m), signalée dans le brut et le guidé ; le classement des ratios ne dépend pas de l'unité. La formule du DR6 écrit « Eh/Dp » pour Ean/Dp. |
| Q3.2 | DT10 montre deux zones hachurées de chaque type, l'énoncé ne donne qu'une valeur de S1 et de S2 | Moyenne | Valeurs prises telles que l'énoncé les donne : Sm ≈ 3,17 m², Smt ≈ 10,8 ha. Si S1 et S2 ne désignaient qu'une zone chacune, on obtiendrait Sm ≈ 3,07 m² et Smt ≈ 10,4 ha. |
| Q3.4 | Forme de l'évidement de la figure 5 | Moyenne | Évidement oblong : rectangle a × d (a = partie droite, entre les pointillés) plus un disque de diamètre d, d'où Sa ≈ 1,58 m², cohérent avec la valeur arrondie 1,60 m² donnée en Q3.5. Une lecture « a = longueur totale » donnerait 1,67 m² ; un évidement rectangulaire, 1,65 m². |
| Q3.5 | La relation de l'énoncé écrit « S1 » au lieu de Sa | Mineure | Corrigé en Sa (signalé dans le guidé). |
| Q4.2 | Lecture graphique sur le DT12 | Mineure | F_v ≈ 210 kN (entre 165 kN à 30 m/s et 225 kN à 35 m/s) ; le nombre de pieux (5) est le même pour toute lecture entre 200 et 230 kN. |
| QA.1 | Cotation du DTS1 dense (1 000,00 ; 59,43 ; 64,72 ; 145,00) et entraxe de biellette 190 | Moyenne | Lecture retenue : extrémité inférieure à 59,43 au-dessus du niveau des liaisons A et B, extrémité supérieure à 64,72 au-dessus de C, BC = 190 vertical ; h = 195,29 mm, α ≈ 11,3°, conforme. Cette valeur concorde avec l'inclinaison mesurée sur le dessin (environ 11°). La cote 145,00 n'intervient pas ; une autre lecture de la cotation pourrait conduire à un angle différent. |
| QA.6 | La couche texte du PDF contient « s.6,20 », invisible sur la page imprimée | Mineure | Ignoré : calcul fait avec les valeurs du DTS3 (Re = 75,83 MPa, σmax = 11,10 MPa), s ≈ 6,8. |
| QC.1 | « Hauteur des vagues 60 » sans unité | Mineure | 60 cm pour un entraxe de 1 m ; confirmé par le minimum de la courbe de β (environ 53°) du DRS5. |
| QC.4 | Rayon de contact | Mineure | Ø100 mm coté sur le DTS7, d'où R = 50 mm ; résultat recoupé par la composition des vitesses (2 × 0,05 × 4 = 0,4 m/s). |
| Q5.2, Q5.3 | Adresse de la caméra 1 non donnée ; « nombre de clients » ambigu | Mineure | Adresse proposée hors des adresses connues ; réponse donnant le décompte du schéma (quatre équipements hors routeur, dont trois clients) et la capacité du /27 (29 équipements hors routeur). |

## Contrôles numériques

- Q1.2 : 417,56 + 106,64 + 48,02 = 572,22 t CO₂eq.
- Q1.4 : 7,19 × 15 450 / 6 700 = 16,58 ha.
- Q2.2 : 0,92 × 14,45 = 13,294 MWc.
- Q2.7 : 10 002,5 / 1,58 = 6 330,7 ; 12 673 / 2,05 = 6 182,0 ; 13 053 / 2,51 = 5 200,4 kWh/m.
- Q3.2 : 1 804 × 1 812 = 3 268 848 mm² ; 3 268 848 − 98 388 = 3 170 460 mm² ; × 34 000 = 107 796 m².
- Q3.4 : 631 × 315 + π × 315² / 4 = 276 697 mm² ; 1 852 200 − 276 697 = 1 575 503 mm².
- Q3.5 : 34,4 / 1 600 = 0,0215 m.
- Q4.5 : 47,3 × cos 12° = 46,27 kN ; 210 / 46,27 = 4,54, soit 5 pieux.
- QA.1 : arcsin(0,195 29) = 11,26°.
- QA.6 : 75,83 / 11,10 = 6,83.
- QC.1 et QC.2 : arccos 0,6 = 53,13° ; 180 − 2 × 53,13 = 73,74°.
- QC.4 : 0,050 × 8 = 0,4 m/s.

## Bilan de la revue

- Erreurs majeures : 0.
- Erreurs mineures : 0 erreur de calcul relevée ; les points ci-dessus sont des imprécisions du sujet ou des lectures de figures, tranchées et signalées.
- Questions non traitées : 0.
