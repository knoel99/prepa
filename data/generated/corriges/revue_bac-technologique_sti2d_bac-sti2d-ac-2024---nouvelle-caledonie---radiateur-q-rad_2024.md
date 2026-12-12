# Bac technologique STI2D — Bac STI2D AC 2024 - Nouvelle-Calédonie - Radiateur Q-RAD 2024 · Revue

## Périmètre

Relecture du corrigé brut et du corrigé guidé à partir de l’énoncé 24-2D2IDACNC1, de ses DT et DTS et de ses documents réponses. Le questionnement et les annexes de `sujet.txt` ont été lus en entier. Les planches manquantes dans l’extraction ont été consultées dans le `sujet.pdf` présent dans le même dossier. Les deux versions couvrent les 28 questions, dans l’ordre des deux parties.

## Figures et lectures reportées

| Questions | Limite de l’extraction texte | Vérification sur la planche du sujet |
|---|---|---|
| Q1.3–Q1.4 | Les liens du DT1.4 et les pointages du DR1.2 sont absents du texte. | Le lien entre processeurs et dissipateur identifie les fonctions. Les quatre pointages du DR1.2 couvrent les trois liaisons électriques puis la première liaison thermique. |
| Q2.1–Q2.2 | Les captures de paramétrage du DT1.5 et du DR1.3 sont illisibles dans le texte. | Les trois libellés du bloc de Mur 2 sont reproduits. Pour la fenêtre, seules les cases d’aire et d’épaisseur sont à renseigner. |
| Q2.3 | Le texte donne la cible de 19,5 °C. Le tracé et la position de sa droite de consigne demandent la figure. | Le DT1.7 trace la consigne vers 19 °C. Les corrigés commentent cette droite et rappellent séparément la cible annoncée. Les températures extrêmes sont des lectures approchées. |
| Q2.4–Q2.5 | Le dernier embranchement du DR1.4 et les courbes du DR1.5 sont incomplets dans le texte. | Les trois tests et les quatre paliers du DR1.4 sont lisibles. Les températures du tableau et les heures de franchissement des seuils ont la précision du dessin. L’écart lu à 8 h est au seuil de 0,5 °C, attribué à 40 % par la règle du DR1.4. Le palier bas est prolongé jusqu’à 11 h selon la plage demandée. |
| Q2.9 | L’extraction garde les étiquettes du DT1.9 sans leur géométrie. | Sur la planche, l’aluminium et le magnésium sont clairement dans la zone recherchée. L’étiquette du cuivre chevauche le seuil de 10 €/kg. Le cuivre est la troisième famille attendue au vu de la sélection demandée et des matériaux du DT1.10. Le graphique reste trop sommaire pour attester un prix précis d’alliage. |
| QA.1–QA.3 et QB.1–QB.2 | Les cotes du plan et des coupes et la plage du substrat sont absentes de l’extraction. | Le DTS2.1 donne une aire intérieure de 2,30 m sur 2,73 m et une hauteur sous plafond de 2,50 m. La cote de 2,80 m englobe le muret de 0,07 m. Le DTS2.2 donne 12 à 18 cm pour les vivaces sauvages et le DRS2.2 fixe 18 cm pour la suite. |
| QA.4–QA.5 | Les ordonnées des flèches et les légendes d’isocontraintes manquent. | Sur le DTS2.3, les flèches de grande portée sont d’environ 8,60 et 13,94 mm en module. Les contraintes maximales sont 8,14 et 14,03 MPa. Chaque paire est donnée dans l’ordre sans puis avec terrarium. |
| QC.1–QC.2 | Le diagramme de l’air humide et la résistance du vitrage sont absents du texte. | Le DRS2.4 donne une température de rosée proche de 26 °C pour 30 °C et 80 %. Le DTS2.5 affiche une résistance de 0,0455 m²·K/W et une épaisseur totale de 0,0500 m. Le nom du type « Verre 30 mm » diffère de cette épaisseur et de celle du titre. Le calcul reprend la résistance affichée. |

## Interprétations et hypothèses

- **Q1.2.** Le signe favorable de la ligne « puissance » exprime l’intérêt d’une faible puissance installée pour un local compatible. La puissance de chauffe disponible en pointe donnerait le classement inverse sur cette ligne. Les documents indiquent les plages annoncées et le remboursement. Une comparaison expérimentale des consommations de chauffage à confort identique demanderait des mesures appariées.
- **Q2.4.** La mention d’une ambiance au-dessus de la consigne est traitée comme un cas inclus dans le dernier palier. L’appliquer comme condition supplémentaire laisserait les petits écarts positifs sans consigne de fréquence. Le dernier « non » du DR1.4 couvre tout le domaine jusqu’à 0,5 °C inclus.
- **Q2.6–Q2.7.** Le calcul de durée reprend la moyenne de 10 kWh/jour demandée. Pour le réseau, distinguer le préfixe 192.168.23 du parc et les octets de la trame, qui codent effectivement 192.168.0.22.
- **QA.3 et QB.1–QB.3.** Les masses utilisent l’aire de 6,279 m² avant arrondi et les poids sont calculés avec une pesanteur de 9,81 N/kg. Le nombre minimal de lampes utilise l’éclairement moyen dans le modèle idéal de flux reçu sur la surface utile. Le calcul de suspension place le point froid au niveau du sol du terrarium. Le coût porte sur les cinq lampes imposées en B.3 et une année de 365 jours.
- **QC.3–QD.1.** La température calculée de la face du verre au contact de l’air du terrarium est d’environ 25,3 °C. Elle se situe sous la température de rosée lue, voisine de 26 °C. La conclusion retient donc la condensation côté terrarium et un coût annuel de 296,86 € pour l’éclairage.

## Contrôles des résultats

Les conversions de la trame et les applications numériques ont été recalculées à partir des données de l’énoncé. Les contrôles portent notamment sur les 1 890 impulsions, les 6,3 kWh par jour, le choix de l’aluminium à volume égal, la charge du sol d’environ 31,97 kN, les vérifications de la grande portée et la cohérence du bilan thermique entre les deux températures de surface.
