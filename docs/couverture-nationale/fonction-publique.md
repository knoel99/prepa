# Inventaire national — fonction publique, enseignement, justice, sécurité et défense

État du repérage au 17 novembre 2026. **62 entrées de banques, groupes de concours et organisateurs**, et non 62 concours élémentaires ni une liste exhaustive des corps. Horizon demandé : sessions **2015–2026**. Cette passe identifie des univers officiels vérifiables et des lots bornés ; elle ne prétend pas avoir récupéré tous les sujets de douze années.

Les fichiers JSON et TSV voisins contiennent les mêmes 62 entrées : identifiant, nom, famille, niveau d’accès, source officielle, page d’annales, années constatées, présence au registre, statut, priorité, documents et limites. Les URL proviennent de pages ou de résultats officiels récupérés pendant cette passe. Aucun sujet ou rapport PDF/ZIP n’a été téléchargé ; aucune génération, modification du registre, publication ou API payante n’a été lancée.

## Univers de référence et règles de périmètre

Le [répertoire ministériel des annales de la DGAFP](https://www.fonction-publique.gouv.fr/devenir-agent-public/telecharger-les-annales-de-concours), ouvert pendant le travail, fournit une première nomenclature d’organisateurs de l’État : agriculture, diplomatie, finances, armées civiles, écologie, éducation, enseignement supérieur, intérieur, justice, santé, travail, culture et INSP/IRA. Plusieurs liens historiques redirigent ou sont périmés : leur présence n’est pas une preuve que les fichiers fonctionnent.

La page officielle [Passer un concours — Choisir le service public](https://choisirleservicepublic.gouv.fr/passer-un-concours/) distingue les trois versants et donne le cadre général A/bac+3, B/bac, C/sous-bac. Ce cadre n’est pas une règle universelle de diplôme : assistant ingénieur ITRF, métiers réglementés, ingénieurs, magistrature et voies militaires demandent une lecture de leur statut. Le tableau indique la voie externe ordinaire ; voies internes, troisièmes concours, dispenses et équivalences doivent rester distinctes.

Pour une couverture nationale vérifiable, l’unité à construire ensuite est **organisateur → corps/cadre d’emplois → grade → voie → spécialité/option → session → épreuve → document**. Un dossier documentaire fait partie du sujet ; un rapport commun se rattache aux épreuves qu’il traite. Une meilleure copie n’est pas un corrigé officiel. Un exemple zéro, une mise en situation modèle ou une vidéo d’entretien ne doit pas être étiqueté annale réelle.

- **Territoriale** : le CNFPT/INET organise les quatre cadres A+ administrateur, ingénieur en chef, conservateur des bibliothèques et conservateur du patrimoine. Les autres cadres relèvent des CDG ou organisateurs compétents selon session. Concours-Territorial constitue un point de repérage national ; les portails régionaux/CDG conservent rapports, cadrages et bonnes copies. Dédupliquer les sujets communs entre CDG, tout en conservant les preuves d’organisation. La réussite s’accompagne en principe d’une liste d’aptitude, pas d’un poste attribué automatiquement.
- **Hospitalière** : l’archive du CNG couvre les concours de direction et AAH, pas tous les concours d’hôpitaux. Les recrutements locaux sur titres, les professions de santé et les concours administratifs/techniques d’établissements nécessitent un second inventaire par corps et avis d’ouverture. Une voie sans sujet écrit reste un concours documenté, avec notice et oral, sans fabriquer un sujet.
- **Défense et gendarmerie** : le statut militaire n’est pas la catégorie A/B civile. Distinguer CPGE, admission sur titres, recrutement interne et dossier/oral ; les épreuves mutualisées avec les banques d’écoles ne doivent pas être comptées deux fois. Aucun accès Intradef ou authentifié tenté.
- **Enseignement** : ouvrir la matrice nationale sections/options/voies, puis académies et groupements CRPE. Depuis 2026, tracer séparément bac+3 et bac+5 transitoire ; conserver les programmes et règlements du millésime. CAFEP/CAER, public, Mayotte et sessions supplémentaires ne sont pas interchangeables. La transition ne doit pas être projetée sur 2015–2025.
- **Fonctionnaires parlementaires** : Assemblée et Sénat ont un statut et un calendrier propres. Ils appartiennent à un lot distinct des concours ministériels.

**Hors périmètre principal bac et supérieur** : adjoints administratifs/techniques C, agents de constatation, magasiniers, ATSEM, gardiens-brigadiers de police municipale, caporaux/sapeurs selon voie, GAV/policier adjoint et recrutements sans concours lorsque le diplôme ordinaire exigé est inférieur au bac ou absent. Le fait qu’un bachelier puisse s’y présenter ne les transforme pas en concours de niveau bac. Les dispenses de diplôme n’excluent inversement pas un concours normalement bac/licence. Le surveillant pénitentiaire est une frontière datée : **bac exigé à partir de la deuxième session 2026**, explicitement annoncé par [Justice](https://lajusticerecrute.fr/metiers/surveillant-penitentiaire) ; ne pas classer rétroactivement ses sessions 2015–2025 comme concours bac.

## Ce qui est effectivement confirmé

`annees_confirmees` signifie **années nommées dans l’index officiel ou dans un résultat officiel consulté**, jamais « PDF intégral téléchargé ». Le statut distingue ces deux niveaux. Une liste vide signifie « non dépouillé/non confirmé » et non « concours inexistant ». Pour les archives communes CNG et les bilans CNFPT, la présence de l’année ne prouve pas toutes les épreuves de chaque concours ; les limites le signalent.

Exemples particulièrement exploitables : INSP voie générale 2022–2026 (réforme 2024), IRA 2021–2026, ENM auditeurs 2016–2025, contrôleur Insee 2022–2026, Gendarmerie SOG 2023–2026, Police gardien/commissaire 2023–2026. CNG : index commun 2018–2026 ; INET administrateur : bilans 2015–2025. Sénat assistant : 2015, 2019, session 2021–2022, 2023 et 2025. Les intervalles sont des constats d’index, sans extension aux années absentes.

Comparaison effective avec `BANQUES_EXTERNES` de ce worktree : INSP cinq écrits externes en 2025 et cinq en 2026 ; ENM neuf épreuves 2025 ; agrégation huit écrits 2025 et huit 2026 ; CAPES quatre 2025 et huit 2026. Cela reste un échantillon de matières/voies, même lorsque `existe_registre=true`. Les autres entrées du présent panel ne sont pas déjà représentées comme telles. Ne pas confondre leur future annale avec une épreuve mutualisée existant sous une banque CPGE.

## Tableau du panel

P1 : premier lot documentaire à privilégier ; P2 : décomposition ou accès à consolider ; P3 : faible disponibilité de sujets écrits ou recrutement local/sur titres. L’ordre est éditorial, pas une estimation du volume d’emplois.

| ID | Banque / groupe | Années constatées | Registre | Priorité | État |
|---|---|---|---|---|---|
| `insp_voie_generale` | [INSP — voie générale, externe/Talents, interne, troisième concours, docteurs](https://www.insp.gouv.fr/concours/ressources-utiles/sujets-meilleures-copies-et-rapports-des-jurys/voie-generale) | 2022, 2023, 2024, 2025, 2026 | Partiel | P1 | index_officiel_consulte |
| `ira` | [DGAFP / cinq IRA — attachés d’administration de l’État](https://www.fonction-publique.gouv.fr/devenir-agent-public/les-annales-des-concours) | 2021, 2022, 2023, 2024, 2025, 2026 | Non | P1 | index_officiel_consulte |
| `enm_auditeurs` | [ENM — concours d’auditeurs de justice](https://www.enm.justice.fr/concours/ressources-utiles) | 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | Partiel | P1 | index_officiel_consulte |
| `enm_professionnels` | [ENM — concours professionnels / anciens complémentaires](https://www.enm.justice.fr/concours/ressources-utiles) | 2018, 2019, 2021, 2022, 2023, 2025, 2026 | Non | P1 | index_officiel_consulte |
| `dgfip_inspecteur` | [DGFiP — inspecteur externe](https://rejoindrelesfinancespubliques.economie.gouv.fr/rejoindre-les-finances-publiquesdes-concours-pour-tous-les-niveaux-detudes/devenez-inspecteur-des) | 2025, 2026 | Non | P1 | index_officiel_consulte |
| `dgfip_controleur` | [DGFiP — contrôleur externe](https://rejoindrelesfinancespubliques.economie.gouv.fr/rejoindre-les-finances-publiquesdes-concours-pour-tous-les-niveaux-detudes/devenez-controleur-des) | 2024, 2025, 2026 | Non | P1 | index_officiel_consulte |
| `douane_inspecteur` | [DGDDI — inspecteur externe](https://www.economie.gouv.fr/rejoignez-nous/inspecteur-des-douanes-et-droits-indirects-externe-dgddi) | 2023, 2024, 2025, 2026 | Non | P1 | index_officiel_consulte |
| `douane_controleur_surveillance` | [DGDDI — contrôleur, surveillance externe](https://www.economie.gouv.fr/rejoignez-nous/controleur-des-douanes-et-droits-indirects-branche-de-la-surveillance-externe-dgddi) | 2022, 2023, 2024, 2025, 2026 | Non | P1 | index_officiel_consulte |
| `douane_controleur_operations` | [DGDDI — contrôleur, opérations commerciales externe](https://www.economie.gouv.fr/rejoignez-nous/controleur-des-douanes-branche-des-operations-commerciales-et-dadministration-generale-externe-dgddi) | À relever | Non | P1 | index_officiel_consulte |
| `dgccrf_inspecteur` | [DGCCRF — inspecteur externe](https://www.economie.gouv.fr/rejoignez-nous/inspecteur-externe-dgccrf) | 2025 | Non | P1 | index_officiel_consulte |
| `insee_controleur` | [Insee — contrôleur externe](https://www.insee.fr/fr/information/6485024) | 2022, 2023, 2024, 2025, 2026 | Non | P1 | index_officiel_consulte |
| `insee_attache` | [Insee / ENSAI — attaché statisticien externe](https://www.insee.fr/fr/information/4768691) | À relever | Non | P2 | source_officielle_identifiee_recherche |
| `travail_inspecteur` | [Ministère du Travail — inspecteur du travail](https://travail-emploi.gouv.fr/annales-du-concours-de-linspection-du-travail-2025) | 2024, 2025, 2026 | Non | P2 | indexe_officiel_acces_humain |
| `sante_iass` | [Ministères sociaux — inspecteur de l’action sanitaire et sociale et concours A/B](https://sante.gouv.fr/metiers-et-concours/les-concours/annales-numeriques-des-epreuves-ecrites/les-annales-des-concours/article/les-annales-des-concours-2025) | 2024, 2025, 2026 | Non | P2 | indexe_officiel_acces_humain |
| `meae_chancellerie` | [MEAE — secrétaire de chancellerie](https://www.diplomatie.gouv.fr/fr/concours/secretaire-de-chancellerie) | 2025 | Non | P1 | index_officiel_consulte |
| `meae_a_sic` | [MEAE — affaires étrangères et systèmes d’information](https://www.diplomatie.gouv.fr/fr/concours) | À relever | Non | P2 | portail_officiel_a_decomposer |
| `enseignement_agregation` | [Éducation nationale — agrégation, toutes sections à inventorier](https://www.devenirenseignant.gouv.fr/les-sujets-des-epreuves-d-admissibilite-et-les-rapports-des-jurys-des-concours-de-l-agregation-de-la-1208) | 2018 | Partiel | P1 | index_officiel_identifie_recherche |
| `enseignement_capes` | [Éducation nationale — CAPES, public et privé sous contrat à distinguer](https://www.devenirenseignant.gouv.fr/sujets-et-rapports-des-jurys-concours-du-Capes-de-2026-1657) | 2026 | Partiel | P1 | index_officiel_identifie_recherche |
| `enseignement_crpe` | [Éducation nationale / académies — CRPE](https://www.devenirenseignant.gouv.fr/les-sujets-des-epreuves-ecrites-et-rapports-des-jurys-des-crpe-1163) | 2026 | Non | P1 | index_officiel_consulte |
| `enseignement_capet` | [Éducation nationale — CAPET](https://www.devenirenseignant.gouv.fr/sujets-et-rapports-des-jurys-concours-du-Capet-de-2026-1656) | 2026 | Non | P1 | index_officiel_identifie_recherche |
| `enseignement_caplp` | [Éducation nationale — CAPLP](https://www.devenirenseignant.gouv.fr/sujets-et-rapports-des-jurys-concours-du-caplp-de-2025-1447) | 2025, 2026 | Non | P1 | index_officiel_identifie_recherche |
| `enseignement_capeps` | [Éducation nationale — CAPEPS](https://www.devenirenseignant.gouv.fr/rapports-des-jurys-des-concours-du-capeps-1813) | 2026 | Non | P1 | index_officiel_identifie_recherche |
| `enseignement_encadrement` | [Éducation nationale — personnels de direction, IEN, IA-IPR](https://www.education.gouv.fr/le-concours-de-personnels-de-direction-9947) | À relever | Non | P2 | portail_officiel_a_decomposer |
| `enseignement_cpe_psy` | [Éducation nationale — CPE et psychologues](https://www.education.gouv.fr/bo/2025/Hebdo35/MENH2525453N) | À relever | Non | P2 | portail_officiel_a_decomposer |
| `saenes_commun` | [Éducation nationale / SIEC / rectorats — secrétaire administratif classe normale, concours commun](https://www.education.gouv.fr/concours-de-secretaire-administratif-de-classe-normale-5324) | 2025 | Non | P1 | index_officiel_consulte |
| `interieur_administratif_technique` | [Intérieur — administration, permis, SIC, services techniques](https://www.interieur.gouv.fr/ministere/metiers-du-ministere/je-veux-devenir-agent-public/secretaire-administratif-de-linterieur) | À relever | Non | P2 | portail_officiel_a_decomposer |
| `itrf` | [MESR / centres organisateurs / Université Lyon 1 — ITRF](https://concours.univ-lyon1.fr/annales-des-concours) | À relever | Non | P1 | index_officiel_consulte |
| `bibliotheques_etat` | [MESR — conservateur, bibliothécaire, BIBAS](https://www.enseignementsup-recherche.gouv.fr/fr/s-inscrire-aux-concours-et-examens-professionnels-des-personnels-des-bibliotheques-48534) | 2024, 2025, 2026 | Non | P1 | index_officiel_consulte |
| `inet_administrateur` | [CNFPT / INET — administrateur territorial](https://www.cnfpt.fr/nous-connaitre/nos-missions/champs-daction/concours/rapports-statistiques/national) | 2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | Non | P1 | index_officiel_consulte |
| `inet_ingenieur_chef` | [CNFPT / INET — ingénieur en chef territorial](https://inet.cnfpt.fr/decouvrir-concours-examens-professionnels) | À relever | Non | P2 | portail_officiel_a_decomposer |
| `inet_conservateur_bibliotheques` | [CNFPT / INET — conservateur territorial des bibliothèques](https://inet.cnfpt.fr/decouvrir-concours-examens-professionnels) | À relever | Non | P2 | portail_officiel_a_decomposer |
| `inet_conservateur_patrimoine` | [CNFPT / INET — conservateur territorial du patrimoine](https://inet.cnfpt.fr/decouvrir-concours-examens-professionnels) | À relever | Non | P2 | portail_officiel_a_decomposer |
| `cdg_attache` | [Centres de gestion — attaché territorial](https://www.concours-territorial.fr/preparation.aspx?id=275&spe=102) | 2018, 2022, 2024 | Non | P1 | index_officiel_consulte |
| `cdg_redacteur` | [Centres de gestion — rédacteur territorial](https://www.concours-territorial.fr/preparation.aspx?id=235) | 2021, 2023, 2025 | Non | P1 | index_officiel_consulte |
| `cdg_technicien` | [Centres de gestion — technicien / technicien principal](https://www.concours-territorial.fr/preparation.aspx?id=281&spe=194) | 2024 | Non | P1 | index_officiel_identifie_recherche |
| `cdg_ingenieur` | [Centres de gestion — ingénieur territorial](https://www.concours-territorial.fr/preparation.aspx?id=327&spe=118) | 2023, 2025 | Non | P1 | index_officiel_identifie_recherche |
| `cdg_medicosocial` | [Centres de gestion — assistant socio-éducatif et filières médico-sociales](https://www.concours-territorial.fr/preparation.aspx?id=298&spe=4) | À relever | Non | P3 | concours_sur_titres_ou_oral |
| `police_gpx` | [Police nationale — gardien de la paix](https://www.police-nationale.interieur.gouv.fr/nous-rejoindre/nos-voies-dacces/devenir-policier/gpx/ext) | 2023, 2024, 2025, 2026 | Non | P1 | index_officiel_consulte |
| `police_officier` | [Police nationale — officier de police](https://www.police-nationale.interieur.gouv.fr/nous-rejoindre/nos-voies-dacces/devenir-policier/off/ext) | À relever | Non | P1 | source_officielle_identifiee_recherche |
| `police_commissaire` | [Police nationale — commissaire de police](https://www.police-nationale.interieur.gouv.fr/nous-rejoindre/nos-voies-dacces/devenir-policier/cre/ext) | 2023, 2024, 2025, 2026 | Non | P1 | index_officiel_consulte |
| `gendarmerie_sog` | [Gendarmerie — sous-officier externe](https://www.gendarmerie.interieur.gouv.fr/recrutement/revisions/annales-concours-sous-officier-externe) | 2023, 2024, 2025, 2026 | Non | P1 | index_officiel_consulte |
| `gendarmerie_officier` | [Gendarmerie — officier universitaire / catégorie A](https://www.gendarmerie.interieur.gouv.fr/recrutement/revisions/annales-officier-universitaire-et-officier-categorie-a) | 2025, 2026 | Non | P1 | index_officiel_consulte |
| `spp_officiers` | [DGSCGC / organisateurs habilités — officiers SPP](https://www.securite-civile.interieur.gouv.fr/sengager/devenir-sapeur-pompier-professionnel/annales-et-rapports-du-jury) | 2015, 2018, 2020, 2022 | Non | P1 | index_officiel_consulte |
| `armees_commissaire` | [Service du commissariat des armées — commissaire externe](https://www.defense.gouv.fr/commissariat/recrutement/commissaire-armees/nos-concours/preparer-concours-externes) | 2025 | Non | P2 | indexe_officiel_timeout |
| `armees_eae` | [École de l’air et de l’espace — voies CPGE, licence et titres](https://www.ecole-air-espace.fr/la-formation-de-lofficier-aviateur/reglementation/les-annales/) | 2019, 2020, 2021, 2022, 2023, 2024 | Non | P2 | index_officiel_consulte |
| `armees_civils` | [Ministère des Armées — personnels civils](https://www.defense.gouv.fr/sga/le-sga-en-action/ressources-humaines/recrutements-civils/civils-de-la-defense) | À relever | Non | P2 | portail_officiel_timeout |
| `cng_dh` | [CNG — directeur d’hôpital](https://www.cng.sante.fr/candidats/concours/devenir-dh-d3s-ds/annales-rapports-jurys) | 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025, 2026 | Non | P1 | index_officiel_consulte |
| `cng_d3s` | [CNG — directeur d’établissement sanitaire, social et médico-social](https://www.cng.sante.fr/candidats/concours/devenir-dh-d3s-ds/annales-rapports-jurys) | 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025, 2026 | Non | P1 | index_officiel_consulte |
| `cng_aah` | [CNG — attaché d’administration hospitalière](https://www.cng.sante.fr/candidats/concours/devenir-dh-d3s-ds/annales-rapports-jurys) | 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025, 2026 | Non | P1 | index_officiel_consulte |
| `cng_ds` | [CNG — directeur des soins](https://www.cng.sante.fr/candidats/concours/devenir-dh-d3s-ds/annales-rapports-jurys) | 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025, 2026 | Non | P1 | index_officiel_consulte |
| `hospitaliere_locale` | [Employeurs hospitaliers — concours locaux A/B sur épreuves ou sur titres](https://choisirleservicepublic.gouv.fr/passer-un-concours/) | À relever | Non | P3 | univers_a_construire_local |
| `justice_greffier` | [Justice — greffier des services judiciaires](https://lajusticerecrute.fr/devenezgreffier) | 2020, 2021, 2022, 2023, 2024, 2025, 2026 | Non | P1 | index_officiel_consulte |
| `justice_dsgj` | [Justice — directeur des services de greffe judiciaires](https://lajusticerecrute.fr/actualites/directeur-ou-directrice-des-services-de-greffe-judiciaires) | À relever | Non | P2 | source_officielle_identifiee_recherche |
| `justice_surveillant` | [Justice — surveillant pénitentiaire](https://lajusticerecrute.fr/actualites/surveillant-penitentiaire-deuxieme-session-2026) | À relever | Non | P2 | frontiere_perimetre_reforme |
| `justice_cpip` | [Justice — conseiller pénitentiaire d’insertion et de probation](https://lajusticerecrute.fr/FAQ-concours-conseiller-p%C3%A9nitentiaire-d-insertion-et-de-probation) | À relever | Non | P2 | source_officielle_identifiee_recherche |
| `justice_dpip_dsp` | [Justice — directeurs pénitentiaires (DPIP et DSP)](https://lajusticerecrute.fr/actualites/directeur-penitentiaire-dinsertion-et-de-probation) | 2021, 2022, 2023, 2024, 2025 | Non | P2 | index_officiel_identifie_recherche |
| `agriculture` | [Agriculture — concours A/B administratifs, techniques, enseignement agricole](https://concours.agriculture.gouv.fr/espace-telechargement/annales-depreuves) | À relever | Non | P2 | index_dynamique_a_filtrer |
| `ecologie_transports` | [Transition écologique / transports — ingénieurs, techniciens, ports, aviation](https://recrutement.ecologie.gouv.fr/nous-rejoindre-concours-nos-ministeres) | À relever | Non | P2 | portail_officiel_a_decomposer |
| `culture_patrimoine` | [Culture / INP — patrimoine, documentation, métiers d’art, architecture](https://www.culture.gouv.fr/nous-connaitre/emploi-et-formation/concours-et-examens-professionnels/actualites-des-concours-et-examens-professionnels) | À relever | Non | P2 | portail_officiel_a_decomposer |
| `assemblee` | [Assemblée nationale — concours de fonctionnaires parlementaires](https://www.assemblee-nationale.fr/dyn/travailler-a-l-assemblee-nationale/concours/concours-termines) | 2015, 2023 | Non | P2 | index_officiel_consulte |
| `justice_pjj` | [Justice — éducateur et directeur PJJ](https://lajusticerecrute.fr/index.php/devenez-educateur-de-la-protection-judiciaire-de-la-jeunesse) | À relever | Non | P2 | index_officiel_consulte |
| `senat` | [Sénat — administrateur, administrateur-adjoint, assistant de direction/gestion, débats](https://www.senat.fr/le-senat-et-vous/travailler-au-senat/archives/annales-du-concours-externe-dadministrateur.html) | 2015, 2019, 2021, 2022, 2023, 2025 | Non | P2 | index_officiel_consulte |

## Lots bornés proposés

Chaque lot commence par un manifeste des fichiers réellement accessibles, avec organisateur, voie, millésime, titre et nombre de pages. **Aucune ligne du présent inventaire n’autorise à annoncer un corrigé sans sujet complet.** L’objectif de ces lots est d’établir une couverture mesurable, pas d’engager un volume national indéfini.

| Lot | Périmètre concret | Borne de cette étape | Condition de sortie |
|---|---|---|---|
| FP-01 | IRA 2024–2026 : cas 2024/2025/2026 et QCM 2024 | 4 sujets + rapports disponibles correspondants | Vérifier tous les dossiers, réforme et oral ; isoler fichiers absents |
| FP-02 | INSP externe 2022–2024 | 15 sujets listés au maximum ; 3 rapports communs | Scinder format avant/après réforme ; ne pas refaire 2025–2026 déjà au registre |
| FP-03 | ENM auditeurs 2024 puis remontée 2023 | 1 ZIP annuel par passe ; au plus 12 épreuves avant nouvelle décision | Extraire un manifeste réel, confirmer tous les dossiers et liens ; ne pas supposer neuf épreuves chaque année |
| FP-04 | DGFiP inspecteur et contrôleur, externe 2026 | Au plus 12 fichiers sujets à choisir après manifeste ; rapports 2026 | Distinguer options/réforme et rapport seul versus sujet disponible |
| FP-05 | Douane inspecteur + contrôleur surveillance, externe 2025 | 2 concours, au plus 12 sujets/parties | Rapports, QCM, dossiers complets, langues et sport bien séparés |
| FP-06 | Insee contrôleur externe 2025–2026 | 2 jeux annuels obligatoires/facultatifs + 2 rapports | Éviter duplication ENSAI/CCINP ; vérifier les corrections de QCM s’il y en a |
| FP-07 | CNG AAH, DH, D3S externe 2025 | 3 corps, au plus 12 écrits avant extension | Distinguer cycles préparatoires, format réformé et dossier complet ; DS dans un lot professionnel distinct |
| FP-08 | CDG rédacteur 2025 et attaché 2024, domaine administration générale d’abord | 2 grades ; 1 voie externe ; au plus 8 sujets | Dédupliquer CDG, récupérer notes de cadrage et rapports ; pas toutes spécialités à la fois |
| FP-09 | Police gardien et commissaire externes 2025, gendarmerie SOG 2025 | 3 voies ; 1 session/zone SOG au départ ; au plus 10 sujets | Tenir compte des cas, images/vidéos, tests et épreuves sportives sans les transformer en dissertations |
| FP-10 | Greffier externe 2025, première session, et éducateur PJJ après repérage | Greffier : 2 épreuves ; PJJ : manifeste avant engagement | Vérifier les dossiers/annales PJJ ; ne pas confondre notice d’oral et sujet |
| FP-11 | Enseignement : deux sections absentes par concours, session 2025 d’abord | 2 sections × 2 écrits au maximum par sous-lot | Ajouter programme, rapport et vraie voie ; traiter ensuite 2026 bac+3 à part |
| FP-12 | Parlement : administrateur Sénat 2025 puis assistant 2025 | 2 concours, au plus 12 fichiers | Distinguer écrits et admissions ; niveau statutaire exact dans les notices |

Après ces premiers lots, remonter **2024 → 2020 → 2015**, banque par banque, avec une matrice des années manquantes. Une année où le concours n’a pas été ouvert, une session reportée, un sujet retiré et un fichier bloqué sont quatre états différents. La cible finale doit compter les épreuves documentées et leurs lacunes ; multiplier 62 lignes par 12 années n’a pas de sens.

## Blocages et limites à conserver

- Santé et Travail : la recherche officielle identifie des pages 2024–2026, mais les ouvertures ont présenté une vérification humaine. Conserver le statut et attendre une consultation autorisée ; aucun contournement tenté.
- Armées : les deux pages préparation commissaire/personnels civils ont expiré pendant l’ouverture ; index officiel ou lien DGAFP disponible. L’interne commissaire indique une ressource Intradef ; elle reste hors collecte publique.
- ENM : l’index est récupérable par le moteur web, ce qui ne garantit pas les liens de fichiers ; des 404 ont déjà été observés dans le chantier précédent. Le rétablissement de sujets 2025 ne prouve pas les ZIP de toutes les années.
- Agriculture et Concours-Territorial : formulaires ou liens dynamiques. Une page de préparation accessible ne constitue pas une URL de sujet validée.
- **Eduscol n’a pas été tenté** : le chantier utilisateur de résolution Cloudflare reste réservé. Concours général, Geipi et ECRICOME ne sont pas collectés dans cette mission.
- Inventaire restant : archives ENA 2015–2021, anciens IRA 2015–2020, anciennes sessions de police/gendarmerie, toutes sections enseignantes, concours d’inspection/encadrement, enseignement agricole, INP et autres métiers culturels, maritime/aviation, Banque de France et autres institutions à statut propre, Ville de Paris et organisateurs ultramarins, filières territoriales sport/animation/culture/police municipale, concours locaux hospitaliers, métiers de santé sur titres. Le panel indique ces frontières, sans les déclarer couverts.
- Aucun classement de priorité ne vaut autorisation de réhéberger un document ni preuve de droits de diffusion. Cette passe ne copie que des métadonnées de repérage et liens officiels.

## Contrôles des livrables

JSON et TSV : mêmes 62 identifiants uniques, champs demandés présents, années numériques bornées à 2015–2026, booléens de présence au registre explicites. Lecture des consignes AGENTS/CLAUDE, PLAN-BANQUES et registre effectuée. Seuls `work/national/inventaire-fonction-publique.md`, `.json` et `.tsv` sont écrits par cette mission ; aucun code ni registre modifié.
