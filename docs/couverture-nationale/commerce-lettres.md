# Inventaire national ciblé — commerce, IEP, lettres et ENS, 2015–2026

Relevé du 17 novembre 2026, dans `/workspace/prepa-national`. **33 entrées de périmètre** : banques, voies de recrutement, tests partagés et postes historiques à qualifier ; ce ne sont pas 33 banques indépendantes. Inventaire de travail borné, sans prétention d'exhaustivité universelle des écoles, des masters ou des doubles diplômes.

Les données réutilisables sont dans `inventaire-commerce-lettres.json` et `.tsv`. Chaque entrée donne les onze champs demandés et, dans le JSON, les preuves/limites complémentaires quand elles existent.

## Méthode et sens des années

AGENTS, CLAUDE, PLAN-BANQUES et registre ont été consultés. Contrôle public de pages officielles et de leurs listes de liens ; requêtes HTML filtrées bornées pour BCE et ENS Paris-Saclay. Aucun login, achat, API de génération, collecte globale ou réhébergement. **Aucun PDF BCE ou ECRICOME n'a été ouvert ou téléchargé** : liens uniquement, y compris les annales composites contenant des corrigés officiels. Les résultats de recherche secondaires ont servi à orienter des recherches, jamais à certifier une annale comme officielle.

`annees_confirmees` signifie : session effectivement nommée avec lien documentaire ou page annuelle dans une source officielle observée ; il peut s'agir d'un **sujet, rapport ou dossier d'oral** selon le type indiqué dans les limites. Cela ne certifie pas que toutes les épreuves de l'année sont présentes ni que chaque binaire a été ouvert. Une année seulement visible dans un filtre vide n'est pas retenue. Un titre vide n'est pas retenu. Les PDF officiels seulement repérés dans l'index de recherche sont des **pistes non ouvertes**, séparées des séries HTML confirmées.

Une liste vide ne signifie pas « ce concours n'a jamais publié d'annales » : elle peut signifier compte nécessaire, test propriétaire, banque reconfigurée ou source non retrouvée. Une sélection sur dossier/oral peut néanmoins publier des sujets ou supports : Grenoble et le concours normalien étudiant en sont des exemples. Les pages déjà mises à jour pour **2027** ne sont pas projetées rétroactivement sur les sessions 2015–2026.

## Registre existant à l'ouverture de la mission

| Identifiant actuel | Couverture constatée | Limite |
|---|---|---|
| BCE | 24 fiches 2025 +24 fiches 2026 | Années antérieures et langues ELVi/IENA absentes ; institution conceptrice à distinguer de banque. |
| ECRICOME | 9 fiches 2025 +9 fiches 2026 | Prépa ECG/ECT seulement, langues et autres recrutements non décrits ; lien seulement. |
| BEL | 1 fiche 2022,1 fiche 2024,6 fiches 2025,5 fiches 2026 | Très partiel ; le code regroupe A/L et B/L sous le même nom technique. Aucun renommage proposé ici. |
| IEP | 6 fiches 2025 +6 fiches 2026 | Concours commun1A seulement. Les deux sources 2025/26 sont traitées par l'autre agent désigné ; aucun doublon de collecte. |

BEL A/L et **BLSES B/L** sont des ensembles à distinguer dans l'inventaire. Les épreuves communes aux ENS et celles réutilisées par les écoles de commerce ne doivent pas être dupliquées par établissement. D1 Rennes, D2 Paris-Saclay, les épreuves propres ENS Lyon et les admissions latérales des IEP manquent comme collections identifiées.

## Tableau de décision

Années ci-dessous : au moins un document/page annuelle observé, avec les restrictions précédentes. La colonne « registre » porte sur cette voie précise, pas simplement sur l'existence de son organisme.

| Entrée | Accès | Sessions/documentation confirmées | Registre | Priorité/statut |
|---|---|---|---|---|
| BCE — écrits économiques/commerciaux et épreuves littéraires | bac+2, CPGE ECG/ECT ; anciennes ECE/ECS ; voies littéraires | 2019, 2020, 2021, 2022, 2023, 2024, 2025, 2026 | Partiel/existant | P1 — liens officiels publics |
| BCE — ELVi/IENA, épreuves communes de langues | bac+2 CPGE, plusieurs voies | 2019, 2020, 2021, 2022, 2023, 2024, 2025, 2026 | Absent pour cette voie | P1 — sous ensemble a cataloguer sans doublon |
| ECRICOME PRÉPAS ECG/ECT — anciennes ECS/ECE | bac+2 CPGE | 2019, 2020, 2021, 2022, 2023, 2024, 2025, 2026 | Partiel/existant | P1 — liens officiels publics |
| ECRICOME PRÉPAS LITTÉRAIRES | bac+2 CPGE A/L ou B/L | Non certifiées | Absent pour cette voie | P2 — mutualisation bel blses a verifier |
| ECRICOME TREMPLIN BAC+2 et BAC+3 | bac+2 ou bac+3/4 selon voie | Non certifiées | Absent pour cette voie | P2 — dossier tests partages oral |
| ECRICOME BACHELOR | bac et réorientation | Non certifiées | Absent pour cette voie | P3 — ressources compte oral pas serie annuelle |
| ECRICOME — voies D1/D2 et scientifiques | bac+2/CPGE ou diplôme requis selon voie | Non certifiées | Absent pour cette voie | P3 — voie admission pas banque ecrits certifiee |
| Concours SESAME | bac ou équivalent | Non certifiées | Absent pour cette voie | P2 — annales sous compte |
| Concours ACCÈS post-bac | bac et bac+1 en réorientation | Non certifiées | Absent pour cette voie | P2 — historique ecrits a retrouver |
| ACCÈS admissions parallèles (AST) | bac+2/3/4 selon entrée | Non certifiées | Absent pour cette voie | P3 — dossier tests langue oraux |
| Concours PASS — INSEEC BBA | bac ou équivalent | Non certifiées | Absent pour cette voie | P3 — oral dossier 2026 |
| Passerelle — admissions parallèles | bac+2/3, selon voie | Non certifiées | Absent pour cette voie | P2 — dossier anglais oral pas annales libres confirmees |
| Atout+3 puis Passerelle Bachelor | bac ; Bachelor3 actuel à distinguer du recrutement post-bac historique | Non certifiées | Absent pour cette voie | P3 — banque historique reconfiguree |
| Ambitions+ (historique) | bac+2/3 selon anciens recrutements | Non certifiées | Absent pour cette voie | P3 — non confirme source officielle actuelle |
| Score IAE-Message (SIM) | bac+2/3 et autres niveaux selon formation | Non certifiées | Absent pour cette voie | P3 — test standardise non libre |
| TAGE MAGE — FNEGE | bac+3/4, admissions management selon établissement | Non certifiées | Absent pour cette voie | P3 — test proprietaire exemples seulement |
| TAGE 2 — FNEGE | bac+2 selon établissement | Non certifiées | Absent pour cette voie | P3 — test proprietaire exemples seulement |
| GMAT — GMAC, utilisé en admissions parallèles/master | bac+3/4 ou diplôme requis par école | Non certifiées | Absent pour cette voie | P3 — test proprietaire exemples et blancs |
| GRE General — ETS, accepté par certaines admissions | supérieur, conditions propres aux formations | Non certifiées | Absent pour cette voie | P3 — test proprietaire exemples et blancs |
| ENS-PSL A/L — tronc commun BEL et épreuves propres | bac+2 CPGE littéraire | 2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025, 2026 | Partiel/existant | P1 — archive officielle a etendre |
| Banque Lettres et sciences économiques et sociales B/L (BLSES) | bac+2 CPGE B/L | 2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025, 2026 | Partiel/existant | P1 — archive officielle a etendre |
| ENS de Lyon — concours Lettres et sciences humaines | bac+2 CPGE A/L | 2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025, 2026 | Absent pour cette voie | P1 — archive officielle banque absente |
| ENS Rennes — Droit-économie, ancien D1 | bac+2 CPGE D1, cursus universitaire associé | 2015, 2016, 2017, 2018, 2019, 2022, 2023, 2024, 2025, 2026 | Absent pour cette voie | P1 — sources officielles banque absente |
| ENS Paris-Saclay — économie et gestion, ex-D2 | bac+2 CPGE D2 ; options/voies à distinguer | 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025, 2026 | Absent pour cette voie | P1 — sources officielles banque absente |
| ENS-PSL — concours normalien étudiant Lettres | bac+2/3 selon recrutement disciplinaire | 2025, 2026 | Absent pour cette voie | P2 — sujets oraux publics hors registre |
| ENS-PSL — sélection internationale Lettres | études supérieures antérieures à l’étranger ; conditions spécifiques | 2015, 2016, 2017, 2018, 2019, 2021, 2022, 2023, 2026 | Absent pour cette voie | P2 — archive partielle hors registre |
| Réseau ScPo — concours commun de première année | bac et bac+1, conditions annuelles | 2015, 2016, 2017, 2018, 2019, 2022, 2023, 2024, 2025, 2026 | Partiel/existant | P1 — archive officielle a etendre |
| Sciences Po Paris — Collège universitaire | bac ou équivalent | Non certifiées | Absent pour cette voie | P2 — historique ecrits puis dossier oral |
| Sciences Po Bordeaux — première année | bac ou équivalent | 2020, 2021, 2022, 2023, 2024, 2025 | Absent pour cette voie | P2 — rapports publics admission sans annales ecrites confirmees |
| Sciences Po Bordeaux — entrée en quatrième année | bac+3 ou équivalent | 2016, 2017, 2018, 2019, 2021, 2022, 2024, 2025 | Absent pour cette voie | P1 — annales publiques hors registre |
| Sciences Po Grenoble-UGA — première année | bac et réorientation | 2025, 2026 | Absent pour cette voie | P2 — oral avec support public |
| Sciences Po Lyon — concours d’entrée en deuxième année | bac+1 validé,60ECTS | 2024, 2025, 2026 | Absent pour cette voie | P1 — annales publiques hors registre |
| Autres admissions latérales des IEP — à ventiler par institut | bac+1 à bac+3 selon voie | Non certifiées | Absent pour cette voie | P3 — perimetre non audite |

## Constatations qui changent le plan

**BCE : une extension solide commence en 2019.** Le portail officiel actuel ne propose que 2019–2026. Huit pages HTML filtrées ont été lues, avec résultats réels :146 documents 2019,160 en 2020,162 en 2021,148 en 2022,149 en 2023,137 en 2024,124 en 2025,119 en 2026. Ce sont des sujets, rapports, statistiques et bonnes copies, **pas un nombre d'épreuves**. Des liens officiels isolés 2017/2018 sont indexés mais n'ont pas été ouverts ;2015/2016 restent non confirmés dans cette recherche. Ne pas étendre automatiquement toutes les URL jusqu'à 2015. [Portail officiel BCE](https://www.concours-bce.com/annales).

**ECRICOME : série 2019–2026 et distinction des ressources.** La page HGGMC liste sujets et annales de chacune de ces huit sessions ; les pages de langues et de résumé offrent d'autres ressources au-delà des neuf fiches actuelles. Les annales composites comportent potentiellement des corrigés officiels : métadonnées de rôle nécessaires et politique lien seulement conservée. Les sources officielles isolées 2016/2018 repérées dans l'index ne deviennent pas une couverture intégrale 2015–2018. Tremplin, Bachelor, D1/D2, scientifiques et littéraires sont des voies distinctes ; un TAGE ou un écrit BEL partagé ne devient pas un nouvel écrit à chaque école. [HGGMC](https://www.ecricome.org/ecricome-prepa-hggmc/), [langues](https://www.ecricome.org/ecricome-prepa-langues-vivantes/).

**Lettres ENS : gros manque du registre, sources publiques déjà structurées.** L'index ENS-PSL donne des pages annuelles A/L et B/L2015–2026 ; l'ENS Lyon a également ses douze pages de sessions. Ce constat de disponibilité d'index ne vaut pas vérification de tous les binaires ni couverture complète de chaque spécialité. D1 Rennes expose des pages 2015–2019 et 2022–2026 ;2020/2021 restent à qualifier, sans déduire la disparition des écrits de l'annulation des oraux 2020. D2 Paris-Saclay option1 donne des résultats de sujets/rapports pour onze sessions 2016–2026 ; le filtre 2015 est vide. L'option2 est visible dans le moteur mais n'a pas été recensée annuellement ici. [ENS-PSL](https://www.ens.psl.eu/une-formation-d-exception/admission-concours/concours-voie-cpge/concours-voie-cpge-lettres/rapports), [ENS Lyon](https://www.ens-lyon.fr/formation/admission/vue-archives-du-concours-lettres-et-sciences-humaines), [D1 Rennes 2026](https://www.ens-rennes.fr/admission/concours1a/d-e/concours-droit-economie-2026-1), [D2 Saclay](https://ens-paris-saclay.fr/admission/concours/concours-pre-master/annales-concours-pre-master).

**IEP : ne pas fabriquer deux années manquantes.** Le Réseau ScPo indique explicitement que les conditions sanitaires n'ont pas permis la tenue du concours en 2020 et 2021. Les années avec pages annuelles utiles sur 2015–2026 sont donc 2015–2019 et 2022–2026. Bordeaux4A liste des épreuves 2016–2019,2021,2022,2024,2025 et précise l'absence d'écrit 2020 ; cela ne prouve pas une absence d'écrit 2023 ou 2026, seulement une absence de lien dans la liste consultée. Lyon2A offre des annales 2024–2026. [Réseau](https://reseau-scpo.fr/-annales-concours-), [Bordeaux](https://www.sciencespobordeaux.fr/fr/admissions/integrer-le-diplome-de-sciences-po-bordeaux/programmes-et-annales.html), [Lyon2A](https://www.sciencespo-lyon.fr/admission/les-concours/concours-2-annee/).

**Dossier/oral n'équivaut pas toujours à absence de documentation.** Grenoble publie un dossier thématique 2026 et un rapport de jury 2025 pour son oral1A ; ce dossier reste un support d'oral, pas un écrit national. Le concours normalien étudiant Lettres ENS publie des sujets 2025/2026, dont huit sujets d'économie 2026. Bordeaux1A liste des rapports publics d'admission 2020–2025 : ils ne sont pas automatiquement des rapports de correction d'épreuves. La sélection internationale Lettres ENS possède des liens 2015–2019, rapports 2021 et sujets/rapports 2022/2023/2026 ; les intitulés 2024/2025 sans contenu ne sont pas comptés. [Grenoble](https://www.sciencespo-grenoble.fr/admission/concours-premiere-annee), [CNEL2026](https://www.ens.psl.eu/rapports-et-sujets-concours-normalien-etudiant-lettres-2026), [sélection internationale](https://www.ens.psl.eu/une-formation-d-exception/admission-concours/international/concours-selection-internationale-0?lang=fr).

**Post-bac et admissions parallèles : ne pas inventer une banque annuelle libre.** SESAME annonce les annales des trois dernières sessions via prepaSESAME, sous compte ; aucun millésime de fichier effectivement vu, aucune liste annuelle certifiée. ACCÈS a modifié sa page de préparation : la fin des écrits annoncée concerne 2027, donc elle ne permet pas d'écarter les écrits 2015–2026 ; l'ancien lien d'annales donne404. PASS2026, documenté par l'INSEEC, est un dossier et un entretien de30 minutes, pas une épreuve écrite à rechercher. Les anciens sujets PASS, Passerelle ou Ambitions+ ne sont pas déclarés « disponibles » à partir de liens d'organismes de préparation non officiels. [SESAME](https://www.concours-sesame.net/faq.html), [ACCÈS](https://www.concours-acces.com/profil-et-admission/postbac/preparer-son-concours-post-bac/), [PASS2026](https://www.inseec.com/guides/guide-etudiant/concours-pass-tout-savoir-sur-lepreuve-dadmission-et-ses-enjeux/).

**Tests : ressources d'exemple et produits commerciaux, pas copies de sessions.** TAGE MAGE/TAGE2 publient livrets/exemples et commercialisent leurs annales/préparations. Le SIM renvoie aux annales papier ; la page organisatrice était403, et la notice BnF de l'édition 2026 annonce des sessions 2025. GMAT/GRE offrent certains tests d'entraînement officiels gratuits avec compte et d'autres produits payants. Aucun de ces éléments ne justifie une collecte de sujets annuels 2015–2026 ou une reproduction du contenu sous compte. Un test accepté par plusieurs écoles reste un test unique dans le modèle. [TAGE MAGE](https://www.tagemage.fr/page/annales-papier), [TAGE2](https://www.tage2.fr/page/annales-papier), [SIM/IAE Bordeaux](https://www.iae-bordeaux.fr/programmes/etudiants-apprentis/test-sim), [GMAT](https://www.mba.com/exams/gmat-exam/about/sample-questions), [GRE](https://www.ets.org/gre/test-takers/general-test/prepare/test-prep-accessible-formats.html).

## Trois lots concrets proposés

1. **Lot lettres/prépa économique à forte valeur — D1/D2 pilotes 2015/2016 et 2026.** Commencer par les sujets et rapports de droit civil/économie D1 Rennes 2015+2026, puis mathématiques/statistiques et analyse économique D2 Saclay 2016+2026. Avant intégration : manifeste par épreuve/option, programme de la bonne année et séparation écrit/oral/rapport. Étendre ensuite les séries confirmées ;2015 Saclay et 2020/2021 Rennes restent hors lot tant que non vérifiés. Ce lot ouvre deux banques absentes plutôt que de multiplier des variantes d'une banque déjà représentée.
2. **Lot historique BEL/IEP sans conflit — sessions 2019 et 2024 pilotes.** Pour le Réseau ScPo, questions contemporaines/histoire et une langue pour chacune des deux sessions, puis les six autres années historiques confirmées du périmètre 2015–2019/2022–2024. Pour ENS-PSL, français A/L, mathématiques et sciences sociales B/L des deux mêmes années, en réutilisant les fiches 2022/2024 déjà présentes lorsqu'elles existent. ENS Lyon : commencer par une spécialité propre après déduplication du tronc commun BEL. Les sources IEP2025/2026 demeurent à l'agent déjà affecté.
3. **Lot commerce catalogue en lien seulement — BCE/ECRICOME2019 et 2024, puis 2019–2024.** Relever d'abord les mathématiques et une épreuve rédactionnelle de chaque banque sur les deux sessions pilotes, puis ajouter les langues partagées avec leur bonne langue/niveau/concepteur. Livrable du lot : manifeste d'URL officielles et rôles documentaires, **zéro PDF recopié, OCR ou génération**. BCE2015–2018/ECRICOME2015–2018 et admissions historiques restent un sous-lot de recherche, sans URL extrapolée.

SESAME/ACCÈS et tests standardisés : catalogue d'information et de préparation seulement tant qu'aucun sujet libre daté n'a été vérifié. Aucun achat, contournement de compte ou aspiration de banque de questions n'est proposé.

## Limites explicites et contrôles

- Le niveau « accessible à partir du bac » inclut bien CPGE et diplômes supérieurs ; il ne signifie pas que tout recrutement serait accessible directement avec le seul bac.
- Banques communes, voies d'admission et tests sont distingués ; les écoles utilisatrices ne multiplient pas les sujets communs.
- Les admissions propres des écoles de commerce hors banque, les admissions4A/masters de tous les IEP, les doubles diplômes et les anciens tests TEAM/TAGE post-bac ne sont pas intégralement inventoriés. Ils restent un périmètre de recherche ultérieur, pas un constat d'absence de sujets.
- La cessation d'Ambitions+ en 2025 est rapportée par des sources secondaires mais n'a pas été établie ici par une source primaire consultable : statut prudent, aucun faux millésime confirmé.
- Les comptages BCE sont reproductibles via les huit URL filtrées stockées dans les preuves JSON. Les données ne déclarent jamais qu'un ensemble de1146 documents équivaut à1146 épreuves ni à une couverture complète 2015–2026.
- Aucun code, registre, donnée source binaire, secret, workflow, PR ou stockage externe n'a été modifié ; seuls les trois fichiers d'inventaire demandés sont écrits.
