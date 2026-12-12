# ENS-PSL Sélection internationale Lettres — Sociologie — classe, race, genre 2023 · Revue

## Périmètre de la relecture

La relecture porte sur les deux rédactions produites à partir de l’intitulé de l’écrit. Aucune copie antérieure ni aucun rapport de jury n’accompagne la notice du sujet. Les points ci-dessous consignent les vérifications et les précisions apportées en cours de rédaction.

Le fichier `data/sources/annales/ens-psl_selection-internationale-lettres_sociologie-classe-race-genre_2023/sujet.txt`, lu en entier, contient une notice de provenance. Elle indique que la fiche 6, classée parmi les oraux de 2023, rappelle le sujet d’écrit avant le texte d’oral. L’entrée correspondante de `src/bellecopie/corpus/banques_donnees/ens_psl_fac_similes_2023.py` donne le libellé « Sociologie — classe, race, genre ». Une autre entrée de la même fiche concerne l’oral sur l’identification, l’image sociale et l’appartenance.

La dissertation traite les trois termes de l’écrit. La problématique, les terrains français et américains et le plan en trois parties sont des choix de rédaction. La notice ne permet pas d’attribuer à l’ENS une question plus développée, une durée, une longueur ou des attentes de jury. Elle ne contient ni figure ni document à interpréter. Le fac-similé distant n’a pas été consulté.

## Points de fond

| Passage | Risque examiné | Traitement retenu |
|---|---|---|
| Introduction et première partie | Confondre les catégories utilisées pour comparer des personnes avec les rapports qui produisent leurs positions. | Distinguer le pouvoir sur le travail, la racisation et la hiérarchisation des sexes, puis les faire intervenir dans une même décision d’emploi. |
| Affaire General Motors | Attribuer aux plaignantes de 1976 le concept formulé par Crenshaw en 1989 ou présenter des effectifs imaginés comme des données du procès. | Séparer les faits du litige, la lecture de la juriste et l’hypothèse de risques identiques à ancienneté égale. Le tableau proposé au brouillon est un raisonnement sans effectifs. |
| Test de candidatures | Déduire du nom l’origine réelle du candidat ou l’intention du recruteur. | Limiter le résultat à l’effet du signal sur les réponses aux candidatures comparables. |
| Temps domestique | Étendre à tous les couples des moyennes calculées pour une configuration précise. | Reprendre le champ et la ligne du tableau de l’Insee. La condition de temps plein concerne la femme. L’exemple de la délégation à une salariée illustre une hypothèse distincte. |
| Travail domestique et emploi de service | Expliquer une spécialisation professionnelle par une aptitude naturelle ou une origine. | Relier la comparaison régionale de Glenn aux possibilités d’emploi, puis examiner la reconnaissance des qualifications avec Kergoat. |
| Collectifs et grève | Déduire une identité collective d’une position commune ou une sélection raciale de la présence de salariées immigrées. | Distinguer les divisions du métier, les alliances revendiquées à Boston et la négociation des cadences à Paris. Préciser quelles observations seraient nécessaires pour établir une sélection. |

## Appuis documentaires locaux

- Le tableau 3 « Temps domestique quotidien selon la situation familiale et l’emploi des femmes en 2010 », reproduit dans `data/sources/annales/ena_interne_economie_2019/sujet.txt`, donne 4 h 57 et 2 h 57 pour les couples avec au moins un enfant de moins de trois ans lorsque la femme travaille à temps plein. La différence de deux heures porte sur les tâches ménagères et parentales réunies.
- L’extrait du rapport du Défenseur des droits de 2020 conservé dans `data/sources/annales/insp_interne_questions-sociales_2022/sujet.txt` renvoie, en note 3, au test publié dans *Dares Analyses*, n° 076, en 2016. La dissertation en retient le sens de l’écart, sans extrapolation au recrutement final.

Ces extraits servent à contrôler deux exemples de la dissertation. Ils ne font pas partie du sujet de l’ENS. Les autres travaux sont mobilisés comme références de sociologie, sans citation de passage ni attribution au jury.

## Contrôle de forme

La détection automatique de `src/bellecopie/redaction.py` renvoie par défaut le gabarit à questions pour ce libellé de sociologie. L’écrit présente un intitulé unique sans question numérotée. La rédaction et le contrôle de structure suivent donc le gabarit dissertation de `docs/CORRIGES.md`. Le brut comporte la problématique, l’introduction, trois parties et la conclusion, séparées par quatre lignes de rupture. Le guidé reprend l’introduction et la conclusion du brut. Ses six solutions sont précédées de onze indications au total. Le guidé représente 1,97 fois la longueur du brut en caractères. Les contrôles ont porté directement sur les textes, sans création de fichier de métadonnées.
