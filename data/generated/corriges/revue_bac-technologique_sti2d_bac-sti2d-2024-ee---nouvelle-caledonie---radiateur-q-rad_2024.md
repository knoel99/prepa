# Bac technologique STI2D — Bac STI2D 2024 EE - Nouvelle-Calédonie - Radiateur Q-RAD 2024 · Revue

## Périmètre

Rédaction originale à partir de l’intégralité de `sujet.txt`, y compris les documents techniques et les documents réponses. Les éléments graphiques ont été consultés dans le `sujet.pdf` du même répertoire. Les numéros de page ci-dessous sont ceux imprimés sur le sujet. La relecture interne porte sur les 29 questions, de Q1.1 à Q2.11 puis de QA.1 à QD.4, dans les deux versions.

## Écarts et conventions de réponse

| Questions | Point relevé | Traitement dans les corrigés |
| --- | --- | --- |
| Q1.2 | Le signe attribué à la puissance dépend du critère de comparaison. Les fiches renseignent le remboursement et les puissances nominales. | La ligne « puissance » est évaluée selon la réserve de chauffe. La ligne « économies » est évaluée selon la facture d’usage. Les surfaces moyennes sont les milieux des plages annoncées. Une comparaison des kWh exigerait des besoins et des conditions comparables. |
| Q2.4–Q2.5 | La dernière ligne du tableau p. 5 ajoute à l’écart inférieur ou égal à 0,5 °C une mention de température ambiante supérieure à la consigne. Sa lecture littérale laisse les écarts de 0 à 0,5 °C sans affectation. | Le DR1.4 prévoit trois décisions et une dernière branche inconditionnelle. Celle-ci couvre tous les écarts inférieurs ou égaux à 0,5 °C, y compris le dépassement de consigne. |
| Q2.6 | Les puissances et consommations sont des moyennes. À 425 W constants, une journée représenterait 10,2 kWh. | L’énergie du film utilise 425 W et 5 000 h. L’estimation en jours utilise les 10 kWh par jour demandés dans la seconde consigne. |
| Q2.7 et QA.1 | La partie commune énonce 240 radiateurs. La répartition par étage de la partie spécifique en donne 312. De plus, le préfixe de la trame d’exemple est 192.168.0, tandis que celui du réseau à dimensionner est 192.168.23. | Les deux parties étant indépendantes, Q2.7 vérifie la capacité pour 240 appareils et décode séparément 192.168.0.22. QA.1 dénombre 312 radiateurs et en déduit 7 commutateurs. |
| QA.2–QA.3 | Le Sankey donne 417,17 W de pertes, tandis que la simulation de QA.3 est paramétrée à 500 W. | La conclusion sur les températures utilise le scénario à 500 W effectivement présenté. |
| QB.2–QB.3 | Avec la marge de QB.2, le premier calibre suffisant en puissance active est 8 kW. L’estimation affinée de 8 050 W dépasse cette valeur. | Le choix à 8 kVA est donné pour QB.2, avec sa condition en VA. Le choix à 10 kVA couvre la charge affinée. La référence de batterie est déterminée par les capacités en VAh figurant au DTS2.3, suivant le modèle de calcul fourni. |
| QC.1–QC.2 | Le cartouche de retour du DRS2.2 présente des états de boutons sans préciser les opérateurs logiques. Les flèches des cycles p. 21 indiquent les seuils, tandis que la partie D précise l’égalité au démarrage à 27 °C. | L’arrêt normal est donné pour BP_OFF seul et l’ARU déclenche un arrêt prioritaire. Les démarrages thermiques sont traités avec un seuil haut inclus et les arrêts avec un seuil bas strict, conformément à l’exemple d’arrêt du DRS2.2. |
| QD.4 | La p. 19 décrit le secours des seuls commutateurs. Le tableau de la partie B dimensionne l’ASI pour une liste qui inclut le serveur, le modem et le firewall. | Le corrigé distingue le maintien des commutateurs du maintien de la transmission et de la sauvegarde. Ces deux fonctions exigent une alimentation secourue sur toute la chaîne nécessaire. |

## Figures et limites de lecture

| Questions | Document et limite du texte | Résultat établi à partir du PDF local |
| --- | --- | --- |
| Q1.3–Q1.4 | DT1.3, DT1.4 et DR1.2, p. 9–10 et 14. Les liens entre fonctions, blocs et flèches sont en image. | Identification des processeurs et du dissipateur, puis description des flux de part et d’autre de la conversion. |
| Q2.1–Q2.4 | DT1.5, DT1.7, DR1.3 et DR1.4, p. 11–12 et 15. Les champs, courbes et branches sont incomplètement extraits. | Noms des paramètres et unités repris du modèle. Températures de Q2.3 lues à l’ordre de grandeur. Champs et embranchements retranscrits. |
| Q2.5 | DR1.5, p. 16. Le texte conserve deux colonnes préremplies. Les courbes fournissent les autres températures et les heures de changement de palier. | Valeurs d’ambiance arrondies au dixième et basculements lus à quelques minutes près. Vers 8 h, la lecture est à la limite des paliers 60 % et 40 %. Le résultat tabulé retient 40 % à l’écart arrondi de 0,5 °C. |
| Q2.9 | DT1.9, p. 13. L’extraction détache les étiquettes des axes. Le PDF montre les étiquettes, mais les domaines de propriétés ne sont pas discernables. | Les trois familles attendues sont déduites de la zone du diagramme, de l’exclusion de l’argent et de l’or par le prix et du nombre demandé. L’alliage de cuivre est retenu avec réserve, son étiquette jouxtant le seuil de 10 €/kg. Le prix strictement inférieur à ce seuil ne peut être confirmé à partir de l’étiquette seule. |
| QA.2–QA.3 | DRS2.1 et DTS2.1, p. 30 et 24. Le texte donne les valeurs d’exemple du Sankey, mais pas les flèches ni la série de températures. | Branches et destinations repérées sur le Sankey. Bornes temporelles et températures approchées lues sur le DTS2.1. La limite de 40 °C est dépassée dans le local. |
| QB.1–QB.4 | DTS2.2 à DTS2.4, p. 25–27. Le schéma de l’ASI, le catalogue et le diagramme de Ragone sont des éléments graphiques. | Repère D identifié comme contacteur statique. Calibres et capacités recopiés du tableau. Compatibilité du plomb avec une décharge de 15 min appréciée sur le diagramme et la plage de durée du DTS2.4. |
| QC.1–QD.3 | Cycles p. 21, DRS2.2–2.3 p. 30 et DTS2.5–2.6 p. 28–29. Les flèches, la caractéristique de la sonde et les courbes PID manquent au texte. | Les quatre seuils et le sens des transitions sont lus sur les schémas. La pente de la sonde et la température déduite sont des estimations graphiques. Les durées de stabilisation PID sont approchées et permettent de distinguer les réglages 3 et 4. |

## Contrôles

L’ordre et la numérotation suivent le sujet. Les bilans, les conversions et les ordres de grandeur sont identiques dans les deux versions. Les tableaux et le chronogramme permettent de reporter les réponses sur les documents d’origine. Les indications du guidé précèdent les solutions et les rappels sont rattachés aux notions effectivement mobilisées.
