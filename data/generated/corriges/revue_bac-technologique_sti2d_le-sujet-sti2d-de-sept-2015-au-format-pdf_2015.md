# Bac technologique STI2D — Enseignements technologiques transversaux 2015 · Revue

## Périmètre de la relecture

Les deux corrigés ont été rédigés à partir du sujet 15ET2DMLR3. La lecture intégrale de `sujet.txt` couvre les 26 pages, dont les onze documents techniques et les quatre documents réponses. Les figures ont été contrôlées sur le fichier `sujet.pdf` du même dossier. La revue porte sur cette rédaction originale. Aucune copie antérieure ni aucun rapport de jury n’a servi de référence.

Les 28 questions sont traitées dans les deux versions, de Q1.1 à Q1.6 puis de Q2.1 à Q2.22. Les réponses graphiques sont transcrites en tableaux, avec les positions à légender, les parcours à colorier, les coordonnées à reporter et les conditions des transitions.

## Écarts du dossier et décisions de correction

| Question | Enjeu | Constat et traitement |
|---|---|---|
| Q1.4 et Q2.4 | Majeur pour les calculs | L’extraction a perdu une partie des formules. Les pages 4 et 6 du PDF rétablissent les facteurs de transmission du conduit et le facteur $1/2$ de l’énergie solaire disponible. |
| Q1.6 | Écart de totalisation | Les valeurs mensuelles entières des DT4 et DT5 s’additionnent à 45 et 27 kWh. Les colonnes annuelles indiquent 51 et 34 kWh. Pour le bilan demandé, les corrigés retiennent les deux totaux annuels, soit 17 kWh économisés. Les données ne permettent pas de reconstituer les valeurs mensuelles avant leur mise en forme. |
| Q2.7, mars | Mineur | Le DR3 imprime 79 %. Le rapport de 198 à 254 donne 77,95 %, soit 78,0 % à un chiffre après la virgule. Cette cellule est déjà remplie. Les six cases à compléter sont distinguées dans les deux corrigés. |
| Q2.7, année | Majeur pour l’interprétation | Les 73 % préimprimés sont compatibles avec la moyenne arithmétique des douze taux recalculés, soit 73,02 %. L’énergie solaire réellement utilisée vaut 1 940 kWh sur 2 764 kWh. La couverture annuelle pondérée vaut donc 70,2 %. Les 393 kWh d’excédents d’avril à septembre ne sont pas reportés sur l’hiver. |
| Q2.8 | Précision du tracé | L’ordonnée initiale de la droite électrique dessinée sur le DR3 est légèrement supérieure aux 950 € annoncés dans l’équation du DT7. Le calcul précis utilise cette équation et prend 2012 comme origine. L’intersection se situe vers 2018, après 6,15 ans. |
| Q2.13 | Incohérence des hypothèses | La page 8 parle d’une eau maintenue à 60 °C, alors que la courbe du DT9 descend de 60 à environ 53 °C sans apport. La réponse suit les courbes demandées. Les 2,55 kWh de pertes simulées se distinguent des 2,97 kWh d’entretien du tableau. Le contrôle approché de la constante dans le guidé emploie les 290 L nominaux du DT9 et l’écart moyen avec le local. |
| Q2.18 à Q2.20 | Limite documentaire | La page 10 annonce le détail du macro-état de gestion des surchauffes. Le DR4 montre son entrée et son retour au diagramme principal. Le texte de la page 10 et les cycles du DT10 permettent de conclure à la mise en marche, sans attribuer de loi de vitesse supplémentaire à ce mode. |
| Q2.20, point 4 | Majeur pour l’état de la pompe | À 67 °C au capteur et 70 °C au ballon, le DR4 impose l’entrée en refroidissement. Le DT11 commande 100 % à l’entrée, puis donne la garde d’arrêt `[Tbal<85°C]`, déjà vraie. Les deux corrigés indiquent la marche commandée, puis l’arrêt immédiat en lecture littérale. La durée du refroidissement illustré par le DT10 ne se déduit pas de cette garde. Aucun seuil de remplacement n’a été supposé. |

## Lectures graphiques et contrôles numériques

- **Q1.1 à Q1.5.** Les cartes du DT1, absentes de l’extraction textuelle, montrent les zones à 0,1 % du séjour puis les apports des deux conduits. Les valeurs indiquées sont locales. Le DT3 montre un tronçon droit de 600 mm et un diffuseur rond. Les trois facteurs 0,81, 0,98 et 0,91 donnent environ 2 792 lm par conduit. Pour la comparaison de la Q1.3, le quotient vaut 10,29 tubes. Onze tubes permettent d’atteindre ou de dépasser le flux de référence sur 1 m².
- **Q2.1 à Q2.3.** Les cinq blocs à compléter sur le DR1 ont été distingués des trois blocs préremplis. Le tracé du DR2 maintient le fluide primaire dans le serpentin. La dérivation d’eau froide vers le mitigeur est prise en compte.
- **Q2.4 et Q2.5.** Le plan donne environ 30° vers l’ouest par rapport au sud. À 45° d’inclinaison, les abaques du DT6 donnent approximativement 1,00 et 0,96 pour l’inclinaison et l’orientation. L’étoile de Lyon est entre 3,8 et 4,0 kWh/m² par jour. La lecture de 3,9 conduit à 6,74 kWh/jour pour les 4 m² d’entrée. Lire 4,0 conduit à 6,91 kWh/jour. La précision de la carte ne permet pas de départager ces valeurs au centième.
- **Q2.6 à Q2.10.** Le calcul sur 140 L donne 7,32375 kWh par jour et 219,7125 kWh sur trente jours identiques. Le bilan annuel utilise les besoins mensuels propres au DR3. Les 824 kWh d’appoint à 0,13 €/kWh redonnent 107,12 € par an. La différence de coût cumulé sur vingt ans vaut 3 494 € par rapport au chauffe-eau électrique. Les barres d’Esthace 2 dans le DT8 concernent le CESI à appoint électrique.
- **Q2.11 à Q2.14.** Le dessin de la page 9 cote la hauteur intérieure et le diamètre extérieur. La différence des volumes cylindriques et la somme de la paroi latérale et des deux fonds donnent toutes deux 0,08403 m³ de mousse, soit 3,36 kg. Le choix de la ouate de cellulose repose sur les deux indicateurs du DT8 à résistance égale. Le document ne justifie pas une substitution à épaisseur inchangée.
- **Q2.15 à Q2.17.** Les lectures du DR2 donnent environ 2,0 et 1,3 m³/h, puis 80 et 44 W. À la précision du graphe, lire 45 W au minimum donnerait un gain de 43,75 % au lieu de 45 %. La comparaison vaut à durée égale. Le dossier ne fournit pas la répartition annuelle des régimes.
- **Q2.18 à Q2.22.** La consigne de 60 °C du calcul de besoin et le seuil de 65 °C de la régulation hors absence ont été distingués. Le passage des quatre couples de températures dans les gardes du DR4 donne successivement acquisition, production, gestion des surchauffes et refroidissement.

## Contrôle éditorial

Chaque corrigé comporte 28 rubriques de solution dans l’ordre du sujet. Le guidé propose 42 indications, placées avant les solutions, et des rappels de cours. Les formules ont été contrôlées avec KaTeX et les blocs de calcul ont été vérifiés ligne par ligne. Les limites signalées ci-dessus concernent les données et les diagrammes du sujet. Aucune question n’a été écartée.
