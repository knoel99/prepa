# Revue — Bac technologique STI2D AC 2024 · Nouvelle-Calédonie · Radiateur Q.RAD

## Périmètre de la relecture

Le fichier `sujet.txt` demandé est un corrigé de 14 pages, repère `24-2D2I2ACNC1C`. Il a été lu intégralement, documents-réponses compris. Plusieurs lignes renvoient uniquement à un dessin ou à un tableau. Les réponses ont été rédigées à partir de ce texte et vérifiées sur le PDF du même dossier ainsi que sur l’énoncé AC de la session, repère `24-2D2IDACNC1`, présent dans `data/sources/annales/bac-technologique_sti2d_bac-sti2d-ac-2024---nouvelle-caledonie---radiateur-q-rad_2024/`.

Il n’y avait pas de copie IA initiale à noter. Les remarques portent sur les documents sources et sur les choix de rédaction. Les deux versions traitent les **28 questions** dans l’ordre, dont 16 communes et 12 spécifiques. Le regroupement « A.1 à A5 » de la page 9 a été décomposé selon les cinq consignes de l’énoncé. Les documents DR2.1 à DR2.5 du corrigé correspondent aux DRS2.1 à DRS2.5 remis au candidat.

## Correction majeure et conséquence sur le projet

**QC.3 — Critère de condensation inversé, page 9.** Le document conclut à l’absence de condensation en invoquant des températures de surface inférieures au point de rosée. Une surface plus froide que le point de rosée de l’air qui la touche présente justement un risque de condensation. Le diagramme de la page 13 donne environ 26 °C pour l’air du terrarium à 30 °C et 80 % d’humidité relative.

| Face de la vitre | Température calculée | Point de rosée à utiliser | Conclusion corrigée |
|---|---:|---:|---|
| Terrarium | 25,3 °C | Environ 26 °C | Risque de condensation |
| Bureau | 23,7 °C | Au plus 19 °C | Pas de condensation dans le modèle |

L’humidité relative du bureau est inconnue. La température de son air suffit à majorer son point de rosée. Les résultats numériques de QC.1 et QC.2 sont conservés.

**QD.1 — Conséquence majeure, pages 9 et 10.** La conclusion favorable sans réserve repose sur l’erreur de QC.3. Les deux vérifications mécaniques et le calcul d’éclairage sont satisfaisants. La faisabilité reste conditionnée au traitement du risque côté terrarium. Les 296,86 € par an couvrent l’électricité des cinq lampes. Le dossier ne chiffre aucune modification du vitrage.

## Ambiguïtés et écarts numériques

| Question | Nature et portée | Traitement retenu |
|---|---|---|
| Q1.2 | Ambiguïté de libellé | Le DR1.1 de l’énoncé parle d’économies d’énergie et le corrigé d’économies pour le consommateur. Le remboursement justifie l’avantage financier. Les seules puissances nominales ne permettent pas de comparer les consommations réelles. |
| Q1.5 | Deux qualifications admises | La rupture porte sur le double service et son financement. L’amélioration incrémentale se défend en prenant pour référence le radiateur électrique régulé. |
| Q2.4 | Dernière condition ambiguë | Le DR1.4 et les valeurs à 6 h 15, 8 h et 8 h 30 confirment le palier de 40 % pour tout écart inférieur ou égal à 0,5 °C, y compris un faible écart positif. |
| Q2.6 | Deux moyennes légèrement différentes | La donnée de 10 kWh par jour conduit à 212,5 jours. Les 5 000 h en continu correspondent à 208 jours et 8 h à raison de 10,2 kWh par jour. Le second calcul explique la variante arrondie à 208 jours. |
| Q2.7 et Q2.8 | Incohérence du préfixe et écriture abrégée du compteur | Le parc est annoncé en `192.168.23.xxx`. Les octets de la source donnent bien `192.168.0.22`. Le champ de comptage complet est `00 00 07 62` après l’en-tête `07 04`. |
| QA.1 et QA.3 | Hypothèse de coupe et arrondi mineur | L’isolant est conservé comme dans le tableau des charges, bien que la note de la page 11 admette de l’omettre sur sol déjà isolé. Avec 18 cm de substrat, il reste 17 cm de terre. Pour 6,279 m², la masse recalculée sans arrondis intermédiaires est de 3 258,801 kg, contre 3 258,81 kg affichés. Les poids fournis correspondent à 10 N/kg. Le total reste 32,588 kN. |
| QB.1 et QB.3 | Arrondis mineurs | Le quotient lumineux vaut environ 2,32 et impose trois lampes par arrondi supérieur. La facture concerne les cinq lampes choisies. Pour retrouver 296,86 €, on multiplie le tarif par 1 681,92 kWh avant arrondi, au lieu de réutiliser la valeur affichée de 1 682 kWh. |
| QC.2 | Libellé discordant du DTS2.5 | La fiche affiche un nom de type « Verre 30 mm » mais une épaisseur totale de 0,0500 m, conforme au titre de 50 mm. La résistance de 0,0455 m²·K/W est lue directement. |

## Figures et limites de lecture

- **Q1.3 à Q2.3.** Les flèches de la chaîne de puissance, les champs du modèle et les courbes sont absents ou incomplets dans l’extraction. Les PDF permettent de retrouver les quatre flux, les deux dimensions demandées et l’allure de la régulation. La consigne annoncée est de 19,5 °C. Le tracé du DT1.7 se situe près de 19 °C et ne permet pas d’affirmer une tenue exacte à 19,5 °C.
- **Q2.4 et Q2.5.** L’algorigramme et le tracé ont été lus sur les pages 6 et 7 du PDF du corrigé. Les neuf relevés ne montrent pas le palier de 80 %. Le passage par 17,5 °C sous consigne de 19,5 °C le situe vers 7 h 20. Les horaires des franchissements sont graphiques. Le dernier palier est prolongé jusqu’à 11 h, fin de l’intervalle demandé, avec la dernière consigne et une ambiance encore supérieure à celle-ci.
- **Q2.9.** Dans le DT1.9, les axes et les noms sont visibles, mais les domaines des alliages ne se distinguent pas suffisamment pour en déduire un prix ou une conductivité précis. Les trois familles sont explicitement indiquées page 4 du corrigé. Le calcul carbone utilise uniquement les valeurs du DT1.10.
- **QA.1 à QA.5 et QC.1.** La coupe, les cotes, les déformées et les échelles de contraintes ont été contrôlées sur les DTS2.1 à DTS2.3. Le tracé du diagramme de l’air humide a été vérifié page 13 du corrigé. La température de rosée conserve la précision d’une lecture graphique.
